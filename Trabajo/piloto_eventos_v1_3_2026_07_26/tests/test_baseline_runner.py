import json
from pathlib import Path

import pytest

from scripts.evaluate_baselines import _load_rows, evaluate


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


def test_runner_rejects_wrong_baseline_identity(tmp_path: Path):
    output = tmp_path / "OUTPUT_B1.json"
    output.write_text(json.dumps({"baseline_id": "B2", "items": []}), encoding="utf-8")
    with pytest.raises(ValueError, match="baseline_id_invalido"):
        _load_rows(output, "B1")


def test_runner_rejects_untyped_abstention(tmp_path: Path):
    output = tmp_path / "OUTPUT_B1.json"
    output.write_text(json.dumps({"baseline_id": "B1", "items": [{
        "uid_documento": "A1", "mencion_id": "M1", "span_inicio": "",
        "span_fin": "", "evidencia_textual": "SIN_EVENTO",
        "decision_status": "abstained", "abstention_reason": "duda",
    }]}), encoding="utf-8")
    with pytest.raises(ValueError, match="abstencion_sin_razon_tipificada"):
        _load_rows(output, "B1")
