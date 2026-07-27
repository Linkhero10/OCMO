from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import pandas as pd
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.alignment import build_mention_map, translate_rows  # noqa: E402
from src.contracts import (  # noqa: E402
    validate_correferences,
    validate_document,
    validate_row,
)
from src.integration import (  # noqa: E402
    build_counterbalanced_resolver_sheet,
    build_resolver_sheet,
    integrate_reference,
    restore_resolver_order,
    validate_resolver_coverage,
)


LOCAL = ROOT / "_local_no_versionar"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_response(path: Path, adjudicator_id: str) -> list[dict[str, object]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("adjudicator_id") != adjudicator_id:
        raise ValueError(f"adjudicator_id_invalido:{path.name}")
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError(f"items_invalidos:{path.name}")
    return [dict(item) for item in items]


def validate_response(rows: list[dict[str, object]], packet: pd.DataFrame) -> None:
    packet_uids = set(packet["uid_documento"].astype(str))
    response_uids = {str(row.get("uid_documento", "")) for row in rows}
    if response_uids != packet_uids:
        raise ValueError("cobertura_documental_incompleta")
    texts = dict(zip(packet["uid_documento"].astype(str),
                     packet["texto_completo"].astype(str)))
    row_errors = []
    for row in rows:
        row_errors.extend(validate_row(row))
    if row_errors:
        raise ValueError("filas_invalidas:" + ",".join(sorted(set(row_errors))))
    coreference_errors = validate_correferences(rows)
    if coreference_errors:
        raise ValueError(
            "correferencias_invalidas:"
            + ",".join(sorted(set(coreference_errors)))
        )
    for uid, frame in pd.DataFrame(rows).groupby("uid_documento"):
        errors = validate_document(frame, texts[str(uid)])
        if errors:
            raise ValueError(f"documento_invalido:{uid}:" + ",".join(errors))


def prepare() -> None:
    path_a = LOCAL / "RESPUESTA_AI_A.json"
    path_b = LOCAL / "RESPUESTA_AI_B.json"
    packet_a = pd.read_csv(LOCAL / "PAQUETE_AI_A.csv", low_memory=False)
    packet_b = pd.read_csv(LOCAL / "PAQUETE_AI_B.csv", low_memory=False)
    rows_a = load_response(path_a, "AI_A")
    rows_b = load_response(path_b, "AI_B")
    validate_response(rows_a, packet_a)
    validate_response(rows_b, packet_b)

    key = pd.read_csv(LOCAL / "BLIND_KEY_DO_NOT_SHARE.csv")
    doc_map = dict(zip(key["uid_B"].astype(str), key["uid_A"].astype(str)))
    mention_map = build_mention_map(rows_a, rows_b, doc_map)
    rows_b_aligned = translate_rows(rows_b, doc_map, mention_map)
    texts_a = dict(zip(packet_a["uid_documento"].astype(str),
                       packet_a["texto_completo"].astype(str)))
    sheet = build_resolver_sheet(rows_a, rows_b_aligned, texts_a)
    payload = {
        "artifact_type": "blind_disagreement_sheet",
        "source_response_hashes": {"AI_A": sha(path_a), "AI_B": sha(path_b)},
        "cases": sheet,
    }
    (LOCAL / "DISCREPANCIAS_AI_R.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (LOCAL / "ALIGNED_A.json").write_text(
        json.dumps(rows_a, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (LOCAL / "ALIGNED_B.json").write_text(
        json.dumps(rows_b_aligned, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"RESOLVER SHEET READY: {len(sheet)} disagreement cases")


def prepare_v2() -> None:
    source_path = LOCAL / "DISCREPANCIAS_AI_R.json"
    rejected_path = LOCAL / "RESPUESTA_AI_R.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    config = json.loads(
        (ROOT / "config" / "experiment_v1_3_1.json").read_text(encoding="utf-8")
    )
    cases, option_map = build_counterbalanced_resolver_sheet(
        source["cases"], int(config["seed"])
    )
    payload = {
        "artifact_type": "blind_disagreement_sheet_counterbalanced_v2",
        "source_sheet_sha256": sha(source_path),
        "rejected_resolver_sha256": sha(rejected_path),
        "counterbalance_seed": int(config["seed"]),
        "cases": cases,
    }
    (LOCAL / "DISCREPANCIAS_AI_R2.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (LOCAL / "AI_R2_OPTION_MAP.json").write_text(
        json.dumps(option_map, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"COUNTERBALANCED RESOLVER SHEET READY: {len(cases)} cases")


def finalize() -> None:
    rows_a = json.loads((LOCAL / "ALIGNED_A.json").read_text(encoding="utf-8"))
    rows_b = json.loads((LOCAL / "ALIGNED_B.json").read_text(encoding="utf-8"))
    resolver_path = LOCAL / "RESPUESTA_AI_R.json"
    resolver = json.loads(resolver_path.read_text(encoding="utf-8"))
    if resolver.get("resolver_id") != "AI_R":
        raise ValueError("resolver_id_invalido")
    reference = integrate_reference(rows_a, rows_b, resolver.get("resolutions", []))
    reference_path = LOCAL / "PROVISIONAL_MULTI_AI_REFERENCE.json"
    reference_path.write_text(
        json.dumps({"reference_type": "provisional_multi_ai_reference",
                    "items": reference}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    lock = {
        "artifact_type": "provisional_multi_ai_reference_lock",
        "reference_path": reference_path.name,
        "reference_sha256": sha(reference_path),
        "resolver_sha256": sha(resolver_path),
        "human_validation_claimed": False,
        "reference_locked": True,
        "baselines_executed": False,
    }
    (LOCAL / "REFERENCE_LOCK.json").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8"
    )
    print(f"REFERENCE LOCKED: {len(reference)} mention records")


def finalize_v2() -> None:
    rows_a = json.loads((LOCAL / "ALIGNED_A.json").read_text(encoding="utf-8"))
    rows_b = json.loads((LOCAL / "ALIGNED_B.json").read_text(encoding="utf-8"))
    resolver_path = LOCAL / "RESPUESTA_AI_R2_CORREGIDA.json"
    resolver = json.loads(resolver_path.read_text(encoding="utf-8"))
    if resolver.get("resolver_id") != "AI_R2":
        raise ValueError("resolver_id_invalido")

    schema = json.loads(
        (ROOT / "schemas" / "resolution.schema.json").read_text(encoding="utf-8")
    )
    schema_errors = list(Draft202012Validator(schema).iter_errors(resolver))
    if schema_errors:
        raise ValueError("resolver_schema_invalido")

    sheet_path = LOCAL / "DISCREPANCIAS_AI_R2.json"
    sheet = json.loads(sheet_path.read_text(encoding="utf-8"))
    expected = {str(case["case_id"]) for case in sheet["cases"]}
    resolutions = resolver.get("resolutions", [])
    validate_resolver_coverage(resolutions, expected)

    option_map_path = LOCAL / "AI_R2_OPTION_MAP.json"
    option_map = json.loads(option_map_path.read_text(encoding="utf-8"))
    restored = restore_resolver_order(resolutions, option_map)
    reference = integrate_reference(rows_a, rows_b, restored)

    row_errors = [error for row in reference for error in validate_row(row)]
    coreference_errors = validate_correferences(reference)
    texts: dict[str, str] = {}
    for case in sheet["cases"]:
        uid = str(case["uid_documento"])
        text = str(case["texto_completo"])
        if uid in texts and texts[uid] != text:
            raise ValueError("texto_documental_inconsistente")
        texts[uid] = text
    document_errors = []
    for uid, frame in pd.DataFrame(reference).groupby("uid_documento"):
        document_errors.extend(validate_document(frame, texts[str(uid)]))
    if row_errors or coreference_errors or document_errors:
        raise ValueError("referencia_integrada_invalida")

    reference_path = LOCAL / "PROVISIONAL_MULTI_AI_REFERENCE.json"
    reference_path.write_text(
        json.dumps(
            {
                "reference_type": "provisional_multi_ai_reference",
                "resolver_version": "AI_R2_counterbalanced_corrected",
                "items": reference,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    lock = {
        "artifact_type": "provisional_multi_ai_reference_lock",
        "reference_path": reference_path.name,
        "reference_sha256": sha(reference_path),
        "response_ai_a_sha256": sha(LOCAL / "RESPUESTA_AI_A.json"),
        "response_ai_b_sha256": sha(LOCAL / "RESPUESTA_AI_B.json"),
        "rejected_resolver_r1_sha256": sha(LOCAL / "RESPUESTA_AI_R.json"),
        "resolver_r2_raw_sha256": sha(LOCAL / "RESPUESTA_AI_R2_GEMINI31_PRO_RAW.json"),
        "resolver_r2_corrected_sha256": sha(resolver_path),
        "counterbalanced_sheet_sha256": sha(sheet_path),
        "option_map_sha256": sha(option_map_path),
        "reference_type": "provisional_multi_ai_reference",
        "human_validation_claimed": False,
        "reference_locked": True,
        "baselines_executed": False,
    }
    (LOCAL / "REFERENCE_LOCK.json").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8"
    )
    print(f"REFERENCE R2 LOCKED: {len(reference)} mention records")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mode",
        choices=["prepare-resolver", "prepare-resolver-v2", "finalize", "finalize-r2"],
    )
    args = parser.parse_args()
    if args.mode == "prepare-resolver":
        prepare()
    elif args.mode == "prepare-resolver-v2":
        prepare_v2()
    elif args.mode == "finalize-r2":
        finalize_v2()
    else:
        finalize()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
