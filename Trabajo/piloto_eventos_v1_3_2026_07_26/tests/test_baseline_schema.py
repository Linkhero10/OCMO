import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]


def validator():
    schema = json.loads(
        (ROOT / "schemas" / "baseline_output.schema.json").read_text(encoding="utf-8")
    )
    return Draft202012Validator(schema)


def valid_payload():
    return {
        "baseline_id": "B2",
        "items": [{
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
            "decision_status": "assigned",
            "abstention_reason": "",
        }],
    }


def test_baseline_item_requires_complete_mention_contract():
    payload = valid_payload()
    payload["items"][0].pop("tipo_mencion")

    assert list(validator().iter_errors(payload))


def test_complete_baseline_item_is_valid():
    assert list(validator().iter_errors(valid_payload())) == []
