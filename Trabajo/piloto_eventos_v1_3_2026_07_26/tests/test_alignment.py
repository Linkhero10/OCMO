import pytest

from src.alignment import translate_rows


def test_translate_b_to_a_rewrites_mentions_and_links():
    b_rows = [
        {"uid_documento": "B-D1", "mencion_id": "B-D1-M01",
         "correferencia_con": ["B-D2-M01"]},
        {"uid_documento": "B-D2", "mencion_id": "B-D2-M01",
         "correferencia_con": ["B-D1-M01"]},
    ]
    translated = translate_rows(
        b_rows,
        {"B-D1": "A-D9", "B-D2": "A-D4"},
        {"B-D1-M01": "A-D9-M03", "B-D2-M01": "A-D4-M02"},
    )
    assert translated[0]["mencion_id"] == "A-D9-M03"
    assert translated[0]["correferencia_con"] == ["A-D4-M02"]


def test_rejects_non_bijective_document_map():
    with pytest.raises(ValueError, match="doc_map_no_biyectivo"):
        translate_rows([], {"B1": "A1", "B2": "A1"}, {})


def test_rejects_missing_link_mapping():
    rows = [{"uid_documento": "B1", "mencion_id": "B1-M01",
             "correferencia_con": ["B1-M02"]}]
    with pytest.raises(ValueError, match="mention_map_falta:B1-M02"):
        translate_rows(rows, {"B1": "A1"}, {"B1-M01": "A1-M01"})


def test_does_not_mutate_source_rows():
    source = [{"uid_documento": "B1", "mencion_id": "B1-M01",
               "correferencia_con": []}]
    translate_rows(source, {"B1": "A1"}, {"B1-M01": "A1-M01"})
    assert source[0]["uid_documento"] == "B1"
