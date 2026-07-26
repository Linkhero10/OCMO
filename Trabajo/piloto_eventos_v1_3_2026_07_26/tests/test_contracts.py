import pandas as pd

from src.contracts import validate_correferences, validate_document, validate_row


def valid_row():
    return {
        "uid_documento": "A-D1",
        "mencion_id": "A-D1-M01",
        "span_inicio": 0,
        "span_fin": 15,
        "span_textual": "Vecinos marchan",
        "tipo_mencion": "acto_contencioso",
        "clase_de_acto": "accion_colectiva",
        "estatus_temporal": "realizado",
        "fecha_evento": "2025-01-02",
        "precision_temporal": "dia",
        "actor_ejecutor": "vecinos",
        "actor_destinatario": "",
        "objeto_institucional": "",
        "objeto_territorial": "bahia",
        "correferencia_con": [],
        "evidencia_textual": "Vecinos marchan",
        "confianza": "alta",
        "nota": "",
    }


def test_non_act_rejects_act_class():
    row = valid_row()
    row.update(tipo_mencion="estado_o_consecuencia",
               clase_de_acto="accion_colectiva")
    assert "clase_de_acto_debe_estar_vacia" in validate_row(row)


def test_act_requires_act_class():
    row = valid_row()
    row["clase_de_acto"] = ""
    assert "clase_de_acto_requerida" in validate_row(row)


def test_sin_evento_cannot_have_span():
    row = valid_row()
    row.update(tipo_mencion="SIN_EVENTO", clase_de_acto="")
    assert "sin_evento_con_span" in validate_row(row)


def test_document_cannot_mix_sin_evento_and_spans():
    event = valid_row()
    empty = valid_row()
    empty.update(mencion_id="A-D1-M00", tipo_mencion="SIN_EVENTO",
                 clase_de_acto="", span_inicio="", span_fin="",
                 span_textual="", evidencia_textual="", fecha_evento="",
                 precision_temporal="desconocida", estatus_temporal="")
    errors = validate_document(pd.DataFrame([event, empty]), "Vecinos marchan")
    assert "sin_evento_coexiste_con_menciones" in errors


def test_offsets_must_reproduce_text():
    row = valid_row()
    row["span_inicio"] = 1
    errors = validate_document(pd.DataFrame([row]), "Vecinos marchan")
    assert "offsets_no_reproducen_span:A-D1-M01" in errors


def test_coreference_must_be_symmetric():
    first = valid_row()
    first["correferencia_con"] = ["A-D1-M02"]
    second = valid_row()
    second.update(mencion_id="A-D1-M02", span_inicio=0, span_fin=15)
    errors = validate_correferences([first, second])
    assert "correferencia_asimetrica:A-D1-M01:A-D1-M02" in errors


def test_cross_document_coreference_is_valid_at_package_level():
    first = valid_row()
    first["correferencia_con"] = ["A-D2-M01"]
    second = valid_row()
    second.update(
        uid_documento="A-D2",
        mencion_id="A-D2-M01",
        correferencia_con=["A-D1-M01"],
    )

    assert validate_correferences([first, second]) == []
