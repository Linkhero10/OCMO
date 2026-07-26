from __future__ import annotations

from collections.abc import Mapping, Sequence


ABSTENTION_REASONS = {
    "no_event_detected",
    "indecidable_span",
    "invalid_offsets",
    "low_type_confidence",
    "no_coreference_candidate",
    "ambiguous_coreference",
    "insufficient_evidence",
    "schema_failure",
}


def validate_automatic_decision(row: Mapping[str, object]) -> list[str]:
    status = str(row.get("decision_status", ""))
    reason = str(row.get("abstention_reason", ""))
    errors = []
    if status not in {"assigned", "abstained"}:
        errors.append("decision_status_invalido")
    elif status == "assigned" and reason:
        errors.append("assigned_con_razon_abstencion")
    elif status == "abstained" and reason not in ABSTENTION_REASONS:
        errors.append("abstencion_sin_razon_tipificada")
    return errors


def selective_risk_curve(
    rows: Sequence[Mapping[str, object]], thresholds: Sequence[float]
) -> list[dict[str, float | int]]:
    total = len(rows)
    result = []
    for threshold in thresholds:
        selected = [row for row in rows if float(row["confidence"]) >= threshold]
        errors = sum(not bool(row["correct"]) for row in selected)
        result.append({
            "threshold": threshold,
            "assigned": len(selected),
            "coverage": len(selected) / total if total else 0.0,
            "risk": errors / len(selected) if selected else 0.0,
        })
    return result
