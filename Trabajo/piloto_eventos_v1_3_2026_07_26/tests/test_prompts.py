from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROMPT_A = ROOT / "prompts" / "PROMPT_AI_A.md"
PROMPT_B = ROOT / "prompts" / "PROMPT_AI_B.md"
PROMPT_R = ROOT / "prompts" / "PROMPT_AI_R.md"
CODEBOOK = ROOT / "CODEBOOK_EVENTOS_V1_3.md"

FORBIDDEN = ["ocmo", "ftd", "hebra", "baseline", "resultado esperado",
             "superioridad", "louvain"]


def test_required_materials_exist():
    assert PROMPT_A.exists() and PROMPT_B.exists() and PROMPT_R.exists()
    assert CODEBOOK.exists()


def test_a_b_prompts_do_not_reveal_system():
    for path in [PROMPT_A, PROMPT_B]:
        text = path.read_text(encoding="utf-8").lower()
        assert not [term for term in FORBIDDEN if term in text]


def test_a_b_require_json_only_and_isolation():
    for path in [PROMPT_A, PROMPT_B]:
        text = path.read_text(encoding="utf-8").lower()
        assert "json válido" in text
        assert "no uses internet" in text
        assert "no abras" in text
        assert "exactamente 15 documentos" in text


def test_resolver_prompt_is_disagreement_only():
    text = PROMPT_R.read_text(encoding="utf-8").lower()
    assert "solo los casos incluidos" in text
    assert "no modifiques acuerdos" in text
    assert "indeterminado" in text


def test_codebook_has_mutually_exclusive_primary_types():
    text = CODEBOOK.read_text(encoding="utf-8")
    for value in ["acto_contencioso", "evento_del_mundo",
                  "estado_o_consecuencia", "discurso_contexto"]:
        assert value in text
    assert "solo `acto_contencioso` recibe `clase_de_acto`" in text
