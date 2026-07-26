from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

from .metrics import detection_f1


RULES = [
    ("acto_contencioso", "accion_colectiva",
     re.compile(r"\b(?:marcharon|marchan|protestaron|protestan|bloquearon|bloquean)\b", re.I)),
    ("acto_contencioso", "accion_judicial",
     re.compile(r"\b(?:presentaron|presentó|interpusieron|interpuso)\s+(?:un\s+)?(?:recurso|demanda|querella)\b", re.I)),
    ("acto_contencioso", "decision_institucional",
     re.compile(r"\b(?:aprobó|rechazó|sancionó|falló|revocó|anuló)\b", re.I)),
    ("evento_del_mundo", "",
     re.compile(r"\b(?:derrame|sismo|terremoto|sequía|marea roja|incendio|episodio crítico)\b", re.I)),
    ("estado_o_consecuencia", "",
     re.compile(r"\b(?:permanece|sigue|continúa|quedó)\s+(?:cerrad[ao]|paralizad[ao]|contaminad[ao]|sin permiso)\b", re.I)),
    ("discurso_contexto", "",
     re.compile(r"\b(?:según|a juicio de|para el experto|de acuerdo con)\b", re.I)),
]


def validate_baseline_output(rows: Sequence[Mapping[str, object]]) -> list[str]:
    errors = []
    for index, row in enumerate(rows):
        if "span_inicio" not in row or "span_fin" not in row:
            errors.append(f"fila_{index}_sin_offsets")
        if not str(row.get("evidencia_textual", "")).strip():
            errors.append(f"fila_{index}_sin_evidencia")
    return errors


def extract_b0(packet: pd.DataFrame) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for _, document in packet.iterrows():
        uid = str(document["uid_documento"])
        text = str(document["texto_completo"])
        counter = 1
        matches = []
        for mention_type, act_class, pattern in RULES:
            for match in pattern.finditer(text):
                matches.append((match.start(), match.end(), mention_type, act_class))
        for start, end, mention_type, act_class in sorted(set(matches)):
            span = text[start:end]
            rows.append({
                "uid_documento": uid,
                "mencion_id": f"{uid}-B0-M{counter:03d}",
                "span_inicio": start,
                "span_fin": end,
                "span_textual": span,
                "tipo_mencion": mention_type,
                "clase_de_acto": act_class,
                "estatus_temporal": "",
                "fecha_evento": "",
                "precision_temporal": "desconocida",
                "actor_ejecutor": "",
                "actor_destinatario": "",
                "objeto_institucional": "",
                "objeto_territorial": "",
                "correferencia_con": [],
                "evidencia_textual": span,
                "confianza": "media",
                "nota": "B0 regla transparente",
                "decision_status": "assigned",
                "abstention_reason": "",
            })
            counter += 1
        if counter == 1:
            rows.append({
                "uid_documento": uid,
                "mencion_id": f"{uid}-B0-M00",
                "span_inicio": "",
                "span_fin": "",
                "span_textual": "",
                "tipo_mencion": "SIN_EVENTO",
                "clase_de_acto": "",
                "correferencia_con": [],
                "evidencia_textual": "SIN_EVENTO",
                "confianza": "baja",
                "decision_status": "abstained",
                "abstention_reason": "no_event_detected",
            })
    return rows


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _overlap(left: Mapping[str, object], right: Mapping[str, object]) -> float:
    try:
        a, b = int(left["span_inicio"]), int(left["span_fin"])
        c, d = int(right["span_inicio"]), int(right["span_fin"])
    except (TypeError, ValueError):
        return 0.0
    overlap = max(0, min(b, d) - max(a, c))
    shorter = min(b - a, d - c)
    return overlap / shorter if shorter else 0.0


def score_baseline(rows: Sequence[Mapping[str, object]], lock_path: Path) -> dict[str, object]:
    if not lock_path.exists():
        raise RuntimeError("reference_not_locked")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    if not lock.get("reference_locked"):
        raise RuntimeError("reference_not_locked")
    reference_path = lock_path.parent / lock["reference_path"]
    if not reference_path.exists() or _sha(reference_path) != lock.get("reference_sha256"):
        raise RuntimeError("reference_hash_mismatch")
    reference_payload = json.loads(reference_path.read_text(encoding="utf-8"))
    reference = [item for item in reference_payload["items"]
                 if item.get("reference_status") != "indeterminado"
                 and item.get("tipo_mencion") != "SIN_EVENTO"]
    predicted = [dict(item) for item in rows if item.get("tipo_mencion") != "SIN_EVENTO"]

    matched = 0
    type_hits = 0
    matched_reference_indices: set[int] = set()
    type_hit_indices: set[int] = set()
    for index, item in enumerate(reference):
        item["_reference_index"] = index
    for uid in sorted({str(item["uid_documento"]) for item in reference}):
        key = [item for item in reference if str(item["uid_documento"]) == uid]
        response = [item for item in predicted if str(item["uid_documento"]) == uid]
        if not key or not response:
            continue
        matrix = np.asarray([[_overlap(a, b) for b in response] for a in key])
        left, right = linear_sum_assignment(-matrix)
        for i, j in zip(left, right):
            if matrix[i, j] >= 0.5:
                matched += 1
                reference_index = int(key[i]["_reference_index"])
                matched_reference_indices.add(reference_index)
                if key[i].get("tipo_mencion") == response[j].get("tipo_mencion"):
                    type_hits += 1
                    type_hit_indices.add(reference_index)
    detection = detection_f1(matched, len(reference), len(predicted))
    by_origin = {}
    for origin in sorted({str(item.get("reference_status", "unknown")) for item in reference}):
        indices = {
            int(item["_reference_index"]) for item in reference
            if str(item.get("reference_status", "unknown")) == origin
        }
        origin_matched = len(indices & matched_reference_indices)
        by_origin[origin] = {
            "reference_mentions": len(indices),
            "matched_mentions": origin_matched,
            "detection_recall": origin_matched / len(indices) if indices else 0.0,
            "type_accuracy_on_matched": (
                len(indices & type_hit_indices) / origin_matched if origin_matched else 0.0
            ),
            "interpretation": "diagnostico_de_dificultad_no_prueba_de_sesgo_compartido",
        }
    return {
        "reference_mentions": len(reference),
        "predicted_mentions": len(predicted),
        "matched_mentions": matched,
        "detection": detection,
        "type_accuracy_on_matched": type_hits / matched if matched else 0.0,
        "by_reference_origin": by_origin,
    }


def _pairs(items: Iterable[tuple[str, str]]) -> set[tuple[str, str]]:
    return {tuple(sorted(pair)) for pair in items}


def failure_funnel(
    true_pairs: Iterable[tuple[str, str]],
    candidates: Iterable[tuple[str, str]],
    accepted_links: Iterable[tuple[str, str]],
    same_cluster: Iterable[tuple[str, str]],
) -> dict[tuple[str, str], str]:
    candidates_set = _pairs(candidates)
    links_set = _pairs(accepted_links)
    clusters_set = _pairs(same_cluster)
    result = {}
    for pair in sorted(_pairs(true_pairs)):
        if pair not in candidates_set:
            result[pair] = "missing_candidate"
        elif pair not in links_set:
            result[pair] = "rejected_link"
        elif pair not in clusters_set:
            result[pair] = "different_cluster"
        else:
            result[pair] = "recovered"
    return result
