from __future__ import annotations

from collections.abc import Mapping, Sequence

import numpy as np
from scipy.optimize import linear_sum_assignment


def require_bijection(mapping: Mapping[str, str], name: str) -> None:
    if len(mapping) != len(set(mapping.values())):
        raise ValueError(f"{name}_no_biyectivo")


def _mapped(mapping: Mapping[str, str], key: str, name: str) -> str:
    try:
        return mapping[key]
    except KeyError as exc:
        raise ValueError(f"{name}_falta:{key}") from exc


def translate_rows(
    rows: Sequence[Mapping[str, object]],
    doc_map: Mapping[str, str],
    mention_map: Mapping[str, str],
) -> list[dict[str, object]]:
    """Translate B rows and links into A's namespace without silent drops."""
    require_bijection(doc_map, "doc_map")
    require_bijection(mention_map, "mention_map")
    translated: list[dict[str, object]] = []
    for source in rows:
        row = dict(source)
        row["uid_documento"] = _mapped(
            doc_map, str(source["uid_documento"]), "doc_map"
        )
        row["mencion_id"] = _mapped(
            mention_map, str(source["mencion_id"]), "mention_map"
        )
        row["correferencia_con"] = [
            _mapped(mention_map, str(link), "mention_map")
            for link in (source.get("correferencia_con", []) or [])
        ]
        translated.append(row)
    return translated


def _overlap(left: Mapping[str, object], right: Mapping[str, object]) -> float:
    try:
        left_start, left_end = int(left["span_inicio"]), int(left["span_fin"])
        right_start, right_end = int(right["span_inicio"]), int(right["span_fin"])
    except (TypeError, ValueError):
        return 0.0
    overlap = max(0, min(left_end, right_end) - max(left_start, right_start))
    shorter = min(left_end - left_start, right_end - right_start)
    return overlap / shorter if shorter > 0 else 0.0


def build_mention_map(
    a_rows: Sequence[Mapping[str, object]],
    b_rows: Sequence[Mapping[str, object]],
    doc_map: Mapping[str, str],
) -> dict[str, str]:
    """Match B mentions to A by offsets; preserve unmatched B explicitly."""
    require_bijection(doc_map, "doc_map")
    a_by_doc: dict[str, list[Mapping[str, object]]] = {}
    b_by_doc: dict[str, list[Mapping[str, object]]] = {}
    for row in a_rows:
        a_by_doc.setdefault(str(row["uid_documento"]), []).append(row)
    for row in b_rows:
        target_doc = _mapped(doc_map, str(row["uid_documento"]), "doc_map")
        b_by_doc.setdefault(target_doc, []).append(row)

    mapping: dict[str, str] = {}
    for document_id in sorted(b_by_doc):
        a_doc = a_by_doc.get(document_id, [])
        b_doc = b_by_doc[document_id]
        matrix = np.zeros((len(a_doc), len(b_doc)), dtype=float)
        for i, a_row in enumerate(a_doc):
            for j, b_row in enumerate(b_doc):
                matrix[i, j] = _overlap(a_row, b_row)
        matched_b: set[int] = set()
        if matrix.size:
            row_idx, col_idx = linear_sum_assignment(-matrix)
            for i, j in zip(row_idx, col_idx):
                if matrix[i, j] >= 0.5:
                    mapping[str(b_doc[j]["mencion_id"])] = str(a_doc[i]["mencion_id"])
                    matched_b.add(j)
        counter = 1
        used_targets = set(mapping.values()) | {
            str(row["mencion_id"]) for row in a_doc
        }
        for j, b_row in enumerate(b_doc):
            if j in matched_b:
                continue
            while True:
                target = f"{document_id}-BONLY-M{counter:03d}"
                counter += 1
                if target not in used_targets:
                    break
            mapping[str(b_row["mencion_id"])] = target
            used_targets.add(target)
    require_bijection(mapping, "mention_map")
    return mapping
