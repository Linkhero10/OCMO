import pytest
import py_compile
from pathlib import Path

from src.integration import build_resolver_sheet, integrate_reference


def test_integration_script_compiles():
    script = Path(__file__).resolve().parents[1] / "scripts" / "integrate_reference.py"
    py_compile.compile(str(script), doraise=True)


def row(mid, tipo="acto_contencioso", clase="accion_colectiva"):
    return {
        "uid_documento": "A-D1",
        "mencion_id": mid,
        "span_inicio": 0,
        "span_fin": 7,
        "span_textual": "Marchan",
        "tipo_mencion": tipo,
        "clase_de_acto": clase,
        "correferencia_con": [],
        "evidencia_textual": "Marchan",
        "confianza": "alta",
    }


def test_resolver_sheet_contains_only_disagreements():
    a = [row("A-D1-M01"), row("A-D1-M02")]
    b = [row("A-D1-M01"), row("A-D1-M02", "estado_o_consecuencia", "")]
    sheet = build_resolver_sheet(a, b, {"A-D1": "Marchan"})
    assert [item["case_id"] for item in sheet] == ["A-D1-M02"]
    assert sheet[0]["opcion_1"]["tipo_mencion"] == "estado_o_consecuencia"
    assert sheet[0]["opcion_2"]["tipo_mencion"] == "acto_contencioso"


def test_option_order_is_deterministic_but_anonymized():
    a = [row("A-D1-M01")]
    b = [row("A-D1-M01", "estado_o_consecuencia", "")]
    first = build_resolver_sheet(a, b, {"A-D1": "Marchan"})
    second = build_resolver_sheet(a, b, {"A-D1": "Marchan"})
    assert first == second
    assert "source" not in first[0]["opcion_1"]


def test_resolver_cannot_overwrite_agreement():
    a = [row("A-D1-M01")]
    with pytest.raises(ValueError, match="resolver_fuera_de_discrepancias"):
        integrate_reference(
            a,
            [row("A-D1-M01")],
            [{"case_id": "A-D1-M01", "decision": "opcion_1"}],
        )


def test_unresolved_disagreement_becomes_indeterminate():
    a = [row("A-D1-M01")]
    b = [row("A-D1-M01", "estado_o_consecuencia", "")]
    reference = integrate_reference(a, b, [])
    assert reference[0]["reference_status"] == "indeterminado"


def test_resolver_selects_anonymized_option():
    a = [row("A-D1-M01")]
    b = [row("A-D1-M01", "estado_o_consecuencia", "")]
    sheet = build_resolver_sheet(a, b, {"A-D1": "Marchan"})
    selected = sheet[0]["opcion_1"]
    reference = integrate_reference(
        a,
        b,
        [{"case_id": "A-D1-M01", "decision": "opcion_1",
          "justificacion": "la evidencia describe un estado", "confianza": "alta"}],
    )
    assert reference[0]["tipo_mencion"] == selected["tipo_mencion"]
    assert reference[0]["reference_status"] == "resolved_by_ai_r"


def test_resolver_can_reject_an_unmatched_mention_by_selecting_absence():
    b = [row("A-D1-BONLY-M001")]
    sheet = build_resolver_sheet([], b, {"A-D1": "Marchan"})
    assert sheet[0]["opcion_2"] is None

    reference = integrate_reference(
        [],
        b,
        [{"case_id": "A-D1-BONLY-M001", "decision": "opcion_2",
          "justificacion": "no corresponde a una mencion independiente",
          "confianza": "alta"}],
    )

    assert reference == []
