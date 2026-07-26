import math

import pytest

from src.metrics import (
    alpha_nominal,
    bootstrap_mean_ci,
    classify_gate,
    classify_gate_interval,
    coreference_metrics,
    detection_f1,
    global_decision,
)


@pytest.mark.parametrize("value,expected", [
    (0.75, "GO"),
    (0.7499, "INTERMEDIATE"),
    (0.60, "INTERMEDIATE"),
    (0.5999, "STOP"),
])
def test_detection_gate_boundaries(value, expected):
    assert classify_gate("detection_f1", value, n=15) == expected


def test_small_n_is_not_evaluable():
    assert classify_gate("coref_conll", 0.90, n=9) == "NOT_EVALUABLE"


def test_interval_gate_requires_strong_evidence_for_go_or_stop():
    assert classify_gate_interval(
        "detection_f1", point=0.80, lower=0.76, upper=0.90, n=15) == "GO"
    assert classify_gate_interval(
        "detection_f1", point=0.80, lower=0.58, upper=0.90, n=15) == "INTERMEDIATE"
    assert classify_gate_interval(
        "detection_f1", point=0.40, lower=0.20, upper=0.59, n=15) == "STOP"
    assert classify_gate_interval(
        "detection_f1", point=0.40, lower=0.20, upper=0.61, n=15) == "INTERMEDIATE"


def test_interval_gate_reserves_not_evaluable_for_small_n():
    assert classify_gate_interval(
        "detection_f1", point=0.90, lower=0.80, upper=0.95, n=9) == "NOT_EVALUABLE"


def test_detection_f1_is_symmetric():
    result = detection_f1(matched=6, total_a=8, total_b=10)
    reverse = detection_f1(matched=6, total_a=10, total_b=8)
    assert result["f1"] == reverse["f1"]
    assert result["precision"] == reverse["recall"]


def test_alpha_nominal_perfect_and_undefined():
    assert alpha_nominal(["a", "b"], ["a", "b"]) == 1.0
    assert math.isnan(alpha_nominal(["a"], ["a"]))


def test_identical_coreference_partition_scores_one():
    clusters = [{"M1", "M2"}, {"M3"}]
    result = coreference_metrics(clusters, clusters)
    assert result["CoNLL_F1"] == 1.0


def test_bootstrap_is_deterministic_by_document():
    values = {f"D{i}": float(i % 2) for i in range(12)}
    assert bootstrap_mean_ci(values, seed=20260726, replicates=200) == \
        bootstrap_mean_ci(values, seed=20260726, replicates=200)


def test_unevaluable_baseline_does_not_sentence():
    """Un baseline que no se pudo medir no puede producir STOP.

    Regresion: `baseline_beats_b0` era booleano, asi que «no evaluable» entraba
    como False y devolvia STOP. Bajo la correccion 3 de la adenda v1.3.1 un
    segundo STOP archiva la operacionalizacion, de modo que una ausencia de
    medicion podia alimentar una decision de archivo.
    """
    gates = {"detection_f1": "GO", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "GO",
             "coref_conll": "GO"}
    assert global_decision(gates, baseline_beats_b0="NOT_EVALUABLE") == "REVISE_ONCE"
    assert global_decision(gates, baseline_beats_b0=None) == "REVISE_ONCE"


def test_unevaluable_baseline_still_yields_to_a_real_stop():
    """No evaluable no blanquea: un STOP demostrado en una puerta manda igual."""
    gates = {"detection_f1": "STOP", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "GO",
             "coref_conll": "GO"}
    assert global_decision(gates, baseline_beats_b0="NOT_EVALUABLE") == "STOP"


def test_demonstrated_baseline_failure_still_stops():
    """False sigue significando lo que el diseno dice: ninguno supera a los triviales."""
    gates = {"detection_f1": "GO", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "GO",
             "coref_conll": "GO"}
    assert global_decision(gates, baseline_beats_b0=False) == "STOP"


def test_global_stop_is_non_compensatory():
    gates = {"detection_f1": "STOP", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "GO",
             "coref_conll": "GO"}
    assert global_decision(gates, baseline_beats_b0=True) == "STOP"


def test_coreference_stop_is_ocmo_no_go():
    gates = {"detection_f1": "GO", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "GO",
             "coref_conll": "STOP"}
    assert global_decision(gates, baseline_beats_b0=True) == "STOP"


def test_coreference_intermediate_can_go_when_other_required_gates_pass():
    gates = {"detection_f1": "GO", "type_alpha": "GO",
             "class_alpha": "GO", "date_accuracy": "INTERMEDIATE",
             "coref_conll": "INTERMEDIATE"}
    assert global_decision(gates, baseline_beats_b0=True) == "GO"
