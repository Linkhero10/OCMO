from src.abstention import selective_risk_curve, validate_automatic_decision


def test_assigned_decision_cannot_have_abstention_reason():
    assert validate_automatic_decision({
        "decision_status": "assigned",
        "abstention_reason": "ambiguous_coreference",
    }) == ["assigned_con_razon_abstencion"]


def test_abstention_requires_typed_reason():
    assert validate_automatic_decision({
        "decision_status": "abstained",
        "abstention_reason": "",
    }) == ["abstencion_sin_razon_tipificada"]


def test_selective_risk_curve_reports_coverage_and_error():
    result = selective_risk_curve([
        {"confidence": 0.9, "correct": True},
        {"confidence": 0.7, "correct": False},
        {"confidence": 0.4, "correct": False},
    ], thresholds=[0.5, 0.8])
    assert result == [
        {"threshold": 0.5, "assigned": 2, "coverage": 2 / 3, "risk": 0.5},
        {"threshold": 0.8, "assigned": 1, "coverage": 1 / 3, "risk": 0.0},
    ]
