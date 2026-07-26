from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import date

import pandas as pd


TIPOS = {
    "acto_contencioso",
    "evento_del_mundo",
    "estado_o_consecuencia",
    "discurso_contexto",
    "INDECIDIBLE",
    "SIN_EVENTO",
}

CLASES_ACTO = {
    "decision_institucional",
    "procedimiento_administrativo",
    "accion_judicial",
    "accion_colectiva",
    "accion_discursiva_formal",
    "acto_de_mercado_o_corporativo",
    "instancia_participativa",
    "otro_acto",
    "INDECIDIBLE",
}

ESTATUS = {"realizado", "anunciado", "retrospectivo", "proyectado", ""}
PRECISIONES = {"dia", "mes", "anio", "desconocida"}
CONFIANZAS = {"alta", "media", "baja"}


def _empty(value: object) -> bool:
    return value is None or str(value).strip() in {"", "nan", "None"}


def validate_row(row: Mapping[str, object]) -> list[str]:
    errors: list[str] = []
    tipo = str(row.get("tipo_mencion", ""))
    clase = str(row.get("clase_de_acto", "")).strip()
    span = str(row.get("span_textual", ""))

    if tipo not in TIPOS:
        errors.append("tipo_mencion_invalido")
    if tipo == "acto_contencioso" and clase not in CLASES_ACTO:
        errors.append("clase_de_acto_requerida")
    if tipo != "acto_contencioso" and clase:
        errors.append("clase_de_acto_debe_estar_vacia")
    if tipo == "SIN_EVENTO" and span:
        errors.append("sin_evento_con_span")
    if tipo != "SIN_EVENTO" and not span:
        errors.append("mencion_sin_span")

    estatus = str(row.get("estatus_temporal", ""))
    if estatus not in ESTATUS:
        errors.append("estatus_temporal_invalido")
    precision = str(row.get("precision_temporal", ""))
    if precision not in PRECISIONES:
        errors.append("precision_temporal_invalida")
    confianza = str(row.get("confianza", ""))
    if confianza not in CONFIANZAS:
        errors.append("confianza_invalida")

    fecha = str(row.get("fecha_evento", "")).strip()
    if precision == "desconocida" and fecha:
        errors.append("fecha_con_precision_desconocida")
    if precision == "dia" and fecha:
        try:
            date.fromisoformat(fecha)
        except ValueError:
            errors.append("fecha_dia_invalida")
    return errors


def validate_document(rows: pd.DataFrame, text: str) -> list[str]:
    errors: list[str] = []
    if rows.empty:
        return ["documento_sin_filas"]

    ids = rows["mencion_id"].astype(str).tolist()
    if len(ids) != len(set(ids)):
        errors.append("mencion_id_duplicado")

    empty_rows = rows[rows["tipo_mencion"] == "SIN_EVENTO"]
    if not empty_rows.empty and len(rows) > 1:
        errors.append("sin_evento_coexiste_con_menciones")
    if len(empty_rows) > 1:
        errors.append("sin_evento_duplicado")

    for _, row in rows.iterrows():
        mid = str(row["mencion_id"])
        if row["tipo_mencion"] != "SIN_EVENTO":
            try:
                start, end = int(row["span_inicio"]), int(row["span_fin"])
            except (TypeError, ValueError):
                errors.append(f"offsets_invalidos:{mid}")
            else:
                if not (0 <= start < end <= len(text)) or text[start:end] != row["span_textual"]:
                    errors.append(f"offsets_no_reproducen_span:{mid}")
    return errors


def validate_correferences(rows: Sequence[Mapping[str, object]]) -> list[str]:
    """Validate links against the full adjudication package namespace."""
    errors: list[str] = []
    links = {
        str(row["mencion_id"]): set(row.get("correferencia_con", []) or [])
        for row in rows
    }
    for mid, related in links.items():
        for other in related:
            if other not in links:
                errors.append(f"correferencia_inexistente:{mid}:{other}")
            elif mid not in links[other]:
                errors.append(f"correferencia_asimetrica:{mid}:{other}")
            if other == mid:
                errors.append(f"autocorreferencia:{mid}")
    return errors
