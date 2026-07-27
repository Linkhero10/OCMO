from pathlib import Path

from scripts.prepare_deliveries import (
    prepare_ab,
    prepare_b2,
    prepare_resolver,
    prepare_resolver_v2,
)


def _touch(path: Path, text: str = "x") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_ab_deliveries_are_source_isolated(tmp_path: Path):
    root = tmp_path / "pilot"
    local = root / "_local_no_versionar"
    for name in ("A", "B"):
        _touch(local / f"PAQUETE_AI_{name}.csv")
        _touch(root / "prompts" / f"PROMPT_AI_{name}.md")
    _touch(root / "CODEBOOK_EVENTOS_V1_3.md")
    _touch(root / "schemas" / "annotation.schema.json", "{}")

    outputs = prepare_ab(root)

    assert set(outputs) == {"AI_A", "AI_B"}
    for name in ("A", "B"):
        files = {path.name for path in outputs[f"AI_{name}"].iterdir()}
        assert files == {
            f"PAQUETE_AI_{name}.csv",
            f"PROMPT_AI_{name}.md",
            "CODEBOOK_EVENTOS_V1_3.md",
            "annotation.schema.json",
        }
        assert not any("KEY" in filename or "RESPUESTA" in filename for filename in files)


def test_resolver_delivery_requires_disagreement_sheet(tmp_path: Path):
    root = tmp_path / "pilot"
    _touch(root / "prompts" / "PROMPT_AI_R.md")
    _touch(root / "CODEBOOK_EVENTOS_V1_3.md")
    _touch(root / "schemas" / "resolution.schema.json", "{}")
    try:
        prepare_resolver(root)
    except FileNotFoundError as error:
        assert error.args[0] == "DISCREPANCIAS_AI_R.json"
    else:
        raise AssertionError("resolver_package_should_be_blocked")


def test_resolver_v2_delivery_excludes_private_option_map(tmp_path: Path):
    root = tmp_path / "pilot"
    _touch(root / "_local_no_versionar" / "DISCREPANCIAS_AI_R2.json", "{}")
    _touch(root / "_local_no_versionar" / "AI_R2_OPTION_MAP.json", "{}")
    _touch(root / "prompts" / "PROMPT_AI_R2.md")
    _touch(root / "CODEBOOK_EVENTOS_V1_3.md")
    _touch(root / "schemas" / "resolution.schema.json", "{}")

    destination = prepare_resolver_v2(root)

    assert {path.name for path in destination.iterdir()} == {
        "DISCREPANCIAS_AI_R2.json",
        "PROMPT_AI_R2.md",
        "CODEBOOK_EVENTOS_V1_3.md",
        "resolution.schema.json",
    }


def test_b2_delivery_uses_one_top_level_contract_and_renames_packet(tmp_path: Path):
    root = tmp_path / "pilot"
    _touch(root / "_local_no_versionar" / "PAQUETE_AI_A.csv", "uid,text\n1,x")
    _touch(root / "_local_no_versionar" / "REFERENCE_LOCK.json", "{}")
    _touch(root / "prompts" / "PROMPT_B2_EXTRACTION.md")
    _touch(root / "CODEBOOK_EVENTOS_V1_3.md")
    _touch(root / "schemas" / "baseline_output.schema.json", "{}")

    destination = prepare_b2(root)

    assert {path.name for path in destination.iterdir()} == {
        "PAQUETE_B2.csv",
        "PROMPT_B2_EXTRACTION.md",
        "CODEBOOK_EVENTOS_V1_3.md",
        "baseline_output.schema.json",
    }
    assert (destination / "PAQUETE_B2.csv").read_text() == "uid,text\n1,x"
