import json
import hashlib
from pathlib import Path

import pandas as pd
import pytest

from src.baselines import (
    extract_b0,
    failure_funnel,
    score_baseline,
    validate_baseline_output,
)


def test_baseline_requires_offsets_and_evidence():
    bad = [{"uid_documento": "A1", "tipo_mencion": "acto_contencioso"}]
    assert validate_baseline_output(bad) == [
        "fila_0_sin_offsets", "fila_0_sin_evidencia"]


def test_b0_returns_literal_offsets_and_distinguishes_state():
    text = "Vecinos marcharon. La planta permanece cerrada."
    packet = pd.DataFrame([{"uid_documento": "A1", "texto_completo": text}])
    rows = extract_b0(packet)
    assert {row["tipo_mencion"] for row in rows} == {
        "acto_contencioso", "estado_o_consecuencia"}
    for row in rows:
        assert text[row["span_inicio"]:row["span_fin"]] == row["span_textual"]


def test_reference_must_be_locked_before_scoring(tmp_path):
    with pytest.raises(RuntimeError, match="reference_not_locked"):
        score_baseline([], tmp_path / "missing-lock.json")


def test_reference_hash_is_verified(tmp_path):
    reference = tmp_path / "reference.json"
    reference.write_text(json.dumps({"items": []}), encoding="utf-8")
    lock = tmp_path / "lock.json"
    lock.write_text(json.dumps({
        "reference_locked": True,
        "reference_path": reference.name,
        "reference_sha256": "0" * 64,
    }), encoding="utf-8")
    with pytest.raises(RuntimeError, match="reference_hash_mismatch"):
        score_baseline([], lock)


def test_reference_origin_is_diagnostic_not_causal(tmp_path):
    reference = tmp_path / "reference.json"
    reference.write_text(json.dumps({"items": [
        {"uid_documento": "A1", "span_inicio": 0, "span_fin": 10,
         "tipo_mencion": "acto_contencioso", "reference_status": "unanimous"},
        {"uid_documento": "A2", "span_inicio": 0, "span_fin": 10,
         "tipo_mencion": "evento_del_mundo", "reference_status": "resolved"},
    ]}), encoding="utf-8")
    lock = tmp_path / "lock.json"
    lock.write_text(json.dumps({
        "reference_locked": True,
        "reference_path": reference.name,
        "reference_sha256": hashlib.sha256(reference.read_bytes()).hexdigest(),
    }), encoding="utf-8")
    result = score_baseline([{
        "uid_documento": "A1", "span_inicio": 0, "span_fin": 10,
        "tipo_mencion": "acto_contencioso",
    }], lock)
    assert result["by_reference_origin"]["unanimous"]["detection_recall"] == 1.0
    assert result["by_reference_origin"]["resolved"]["detection_recall"] == 0.0
    assert {item["interpretation"] for item in result["by_reference_origin"].values()} == {
        "diagnostico_de_dificultad_no_prueba_de_sesgo_compartido"
    }


def test_failure_funnel_assigns_first_lost_stage():
    true_pairs = {("M1", "M2"), ("M3", "M4"), ("M5", "M6")}
    result = failure_funnel(
        true_pairs,
        candidates={("M1", "M2"), ("M3", "M4")},
        accepted_links={("M1", "M2")},
        same_cluster=set(),
    )
    assert result[("M5", "M6")] == "missing_candidate"
    assert result[("M3", "M4")] == "rejected_link"
    assert result[("M1", "M2")] == "different_cluster"
