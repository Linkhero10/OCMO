import json
from pathlib import Path

import pytest

from scripts.evaluate_baselines import evaluate


def test_runner_stays_blocked_without_reference(tmp_path: Path):
    with pytest.raises(RuntimeError, match="reference_not_locked"):
        evaluate(tmp_path)


def test_runner_rejects_missing_model_outputs(tmp_path: Path):
    reference = tmp_path / "reference.json"
    reference.write_text(json.dumps({"items": []}), encoding="utf-8")
    import hashlib
    lock = {
        "reference_locked": True,
        "reference_path": reference.name,
        "reference_sha256": hashlib.sha256(reference.read_bytes()).hexdigest(),
    }
    (tmp_path / "REFERENCE_LOCK.json").write_text(json.dumps(lock), encoding="utf-8")
    with pytest.raises(FileNotFoundError, match="PAQUETE_AI_A.csv"):
        evaluate(tmp_path)

