from __future__ import annotations

import hashlib
from collections.abc import Mapping, Sequence


IGNORED_FOR_AGREEMENT = {"confianza", "nota"}


def validate_resolver_coverage(
    resolutions: Sequence[Mapping[str, object]], expected_case_ids: set[str]
) -> None:
    case_ids = [str(item.get("case_id", "")) for item in resolutions]
    if len(case_ids) != len(set(case_ids)):
        raise ValueError("resolver_case_id_duplicado")
    if set(case_ids) != expected_case_ids:
        raise ValueError("resolver_cobertura_invalida")


def _resolver_stratum(case: Mapping[str, object]) -> str:
    if case.get("opcion_1") is None:
        return "option_1_absent"
    if case.get("opcion_2") is None:
        return "option_2_absent"
    return "both_present"


def build_counterbalanced_resolver_sheet(
    cases: Sequence[Mapping[str, object]], seed: int
) -> tuple[list[dict[str, object]], dict[str, dict[str, str]]]:
    """Counterbalance option order within presence strata, deterministically."""
    grouped: dict[str, list[Mapping[str, object]]] = {}
    for case in cases:
        grouped.setdefault(_resolver_stratum(case), []).append(case)

    displayed_by_id: dict[str, dict[str, object]] = {}
    option_map: dict[str, dict[str, str]] = {}
    for stratum, group in grouped.items():
        ordered = sorted(
            group,
            key=lambda case: hashlib.sha256(
                f"{seed}:{stratum}:{case['case_id']}".encode("utf-8")
            ).hexdigest(),
        )
        for index, source in enumerate(ordered):
            case_id = str(source["case_id"])
            displayed = dict(source)
            swap = index % 2 == 1
            if swap:
                displayed["opcion_1"], displayed["opcion_2"] = (
                    source.get("opcion_2"), source.get("opcion_1")
                )
                option_map[case_id] = {
                    "opcion_1": "opcion_2", "opcion_2": "opcion_1"
                }
            else:
                option_map[case_id] = {
                    "opcion_1": "opcion_1", "opcion_2": "opcion_2"
                }
            displayed_by_id[case_id] = displayed
    return (
        [displayed_by_id[str(case["case_id"])] for case in cases],
        option_map,
    )


def restore_resolver_order(
    resolutions: Sequence[Mapping[str, object]],
    option_map: Mapping[str, Mapping[str, str]],
) -> list[dict[str, object]]:
    """Translate displayed option decisions back to the canonical option order."""
    restored = []
    for source in resolutions:
        item = dict(source)
        decision = str(item.get("decision", ""))
        if decision in {"opcion_1", "opcion_2"}:
            case_id = str(item["case_id"])
            if case_id not in option_map:
                raise ValueError(f"resolver_map_falta:{case_id}")
            item["decision"] = option_map[case_id][decision]
        restored.append(item)
    return restored


def _index(rows: Sequence[Mapping[str, object]]) -> dict[str, dict[str, object]]:
    result = {str(row["mencion_id"]): dict(row) for row in rows}
    if len(result) != len(rows):
        raise ValueError("mencion_id_duplicado")
    return result


def _substantive(row: Mapping[str, object] | None) -> dict[str, object] | None:
    if row is None:
        return None
    return {key: value for key, value in row.items() if key not in IGNORED_FOR_AGREEMENT}


def _public_option(row: Mapping[str, object] | None) -> dict[str, object] | None:
    if row is None:
        return None
    return {key: value for key, value in row.items() if key not in {"source", "adjudicator_id"}}


def build_resolver_sheet(
    a_rows: Sequence[Mapping[str, object]],
    b_rows: Sequence[Mapping[str, object]],
    texts: Mapping[str, str],
) -> list[dict[str, object]]:
    """Build cases only where aligned A and B rows disagree.

    Option 1 is B and option 2 is A. Their source labels are never emitted.
    """
    a_by_id, b_by_id = _index(a_rows), _index(b_rows)
    cases = []
    for mention_id in sorted(set(a_by_id) | set(b_by_id)):
        a, b = a_by_id.get(mention_id), b_by_id.get(mention_id)
        if _substantive(a) == _substantive(b):
            continue
        document_id = str((a or b)["uid_documento"])
        cases.append({
            "case_id": mention_id,
            "uid_documento": document_id,
            "texto_completo": texts.get(document_id, ""),
            "opcion_1": _public_option(b),
            "opcion_2": _public_option(a),
        })
    return cases


def integrate_reference(
    a_rows: Sequence[Mapping[str, object]],
    b_rows: Sequence[Mapping[str, object]],
    resolutions: Sequence[Mapping[str, object]],
) -> list[dict[str, object]]:
    a_by_id, b_by_id = _index(a_rows), _index(b_rows)
    disagreements = {
        mention_id for mention_id in set(a_by_id) | set(b_by_id)
        if _substantive(a_by_id.get(mention_id)) != _substantive(b_by_id.get(mention_id))
    }
    resolution_by_id = {str(item["case_id"]): dict(item) for item in resolutions}
    outside = set(resolution_by_id) - disagreements
    if outside:
        raise ValueError("resolver_fuera_de_discrepancias")

    reference = []
    for mention_id in sorted(set(a_by_id) | set(b_by_id)):
        a, b = a_by_id.get(mention_id), b_by_id.get(mention_id)
        if mention_id not in disagreements:
            row = dict(a)
            row["reference_status"] = "ai_a_b_agreement"
            reference.append(row)
            continue
        resolution = resolution_by_id.get(mention_id)
        if resolution is None or resolution.get("decision") == "indeterminado":
            source = dict(a or b)
            source["reference_status"] = "indeterminado"
            source["alternatives"] = {"opcion_1": _public_option(b),
                                      "opcion_2": _public_option(a)}
            reference.append(source)
            continue
        decision = resolution["decision"]
        if decision == "opcion_1":
            chosen = b
        elif decision == "opcion_2":
            chosen = a
        elif decision == "tercera_respuesta":
            chosen = resolution.get("tercera_respuesta")
            if not isinstance(chosen, Mapping):
                raise ValueError(f"tercera_respuesta_faltante:{mention_id}")
        else:
            raise ValueError(f"decision_resolver_invalida:{mention_id}:{decision}")
        if chosen is None:
            continue
        row = dict(chosen)
        row["reference_status"] = "resolved_by_ai_r"
        row["resolver_justificacion"] = resolution.get("justificacion", "")
        row["resolver_confianza"] = resolution.get("confianza", "")
        reference.append(row)
    return reference
