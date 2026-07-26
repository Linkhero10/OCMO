from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.baselines import extract_b0, score_baseline, validate_baseline_output  # noqa: E402
from src.abstention import validate_automatic_decision  # noqa: E402


def _load_rows(path: Path, expected_baseline: str) -> list[dict[str, object]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("baseline_id") != expected_baseline:
        raise ValueError(f"baseline_id_invalido:{path.name}")
    rows = payload.get("items")
    if not isinstance(rows, list):
        raise ValueError(f"items_invalidos:{path.name}")
    errors = validate_baseline_output(rows)
    for row in rows:
        errors.extend(validate_automatic_decision(row))
    if errors:
        raise ValueError(f"output_invalido:{path.name}:" + ",".join(errors))
    return [dict(row) for row in rows]


def evaluate(local_dir: Path) -> dict[str, object]:
    lock_path = local_dir / "REFERENCE_LOCK.json"
    if not lock_path.exists():
        raise RuntimeError("reference_not_locked")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    if not lock.get("reference_locked"):
        raise RuntimeError("reference_not_locked")

    packet_path = local_dir / "PAQUETE_AI_A.csv"
    if not packet_path.exists():
        raise FileNotFoundError(packet_path.name)
    packet = pd.read_csv(packet_path, low_memory=False)
    model_rows = {"B0": extract_b0(packet)}
    for model in ("B1", "B2"):
        output_path = local_dir / f"OUTPUT_{model}.json"
        if not output_path.exists():
            raise FileNotFoundError(output_path.name)
        model_rows[model] = _load_rows(output_path, model)

    results = {
        "artifact_type": "ocmo_v1_3_baseline_results",
        "reference_type": "provisional_multi_ai_reference",
        "human_validation_claimed": False,
        "models": {
            model: score_baseline(rows, lock_path)
            for model, rows in model_rows.items()
        },
    }
    output_path = local_dir / "BASELINE_RESULTS.json"
    output_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--local-dir", type=Path, default=ROOT / "_local_no_versionar")
    args = parser.parse_args()
    results = evaluate(args.local_dir)
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
