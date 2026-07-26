import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]


def response(third_response):
    return {
        "resolver_id": "AI_R2",
        "resolutions": [{
            "case_id": "A-D1-M01",
            "decision": "tercera_respuesta",
            "tercera_respuesta": third_response,
            "justificacion": "La evidencia exige una reclasificacion.",
            "confianza": "media",
        }],
    }


def mention():
    return {
        "uid_documento": "A-D1",
        "mencion_id": "A-D1-M01",
        "tipo_mencion": "acto_contencioso",
        "span_inicio": 0,
        "span_fin": 7,
        "span_textual": "Marchan",
        "clase_de_acto": "accion_colectiva",
        "correferencia_con": [],
        "evidencia_textual": "Marchan",
        "confianza": "media",
    }


def validator():
    schema = json.loads(
        (ROOT / "schemas" / "resolution.schema.json").read_text(encoding="utf-8")
    )
    return Draft202012Validator(schema)


def test_third_response_requires_complete_mention_contract():
    incomplete = mention()
    incomplete.pop("correferencia_con")

    assert list(validator().iter_errors(response(incomplete)))


def test_complete_third_response_is_valid():
    assert list(validator().iter_errors(response(mention()))) == []
