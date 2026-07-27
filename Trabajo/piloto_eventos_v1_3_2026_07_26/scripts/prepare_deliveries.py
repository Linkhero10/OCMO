from __future__ import annotations

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _reset(directory: Path) -> None:
    if directory.exists():
        shutil.rmtree(directory)
    directory.mkdir(parents=True)


def _copy(source: Path, destination: Path) -> None:
    if not source.exists():
        raise FileNotFoundError(source.name)
    shutil.copy2(source, destination / source.name)


def _copy_as(source: Path, destination: Path, name: str) -> None:
    if not source.exists():
        raise FileNotFoundError(source.name)
    shutil.copy2(source, destination / name)


def prepare_ab(root: Path = ROOT) -> dict[str, Path]:
    local = root / "_local_no_versionar"
    outputs = {}
    for label in ("A", "B"):
        destination = local / f"ENTREGA_AI_{label}"
        _reset(destination)
        _copy(local / f"PAQUETE_AI_{label}.csv", destination)
        _copy(root / "prompts" / f"PROMPT_AI_{label}.md", destination)
        _copy(root / "CODEBOOK_EVENTOS_V1_3.md", destination)
        _copy(root / "schemas" / "annotation.schema.json", destination)
        outputs[f"AI_{label}"] = destination
    return outputs


def prepare_resolver(root: Path = ROOT) -> Path:
    local = root / "_local_no_versionar"
    sheet = local / "DISCREPANCIAS_AI_R.json"
    if not sheet.exists():
        raise FileNotFoundError(sheet.name)
    destination = local / "ENTREGA_AI_R"
    _reset(destination)
    _copy(sheet, destination)
    _copy(root / "prompts" / "PROMPT_AI_R.md", destination)
    _copy(root / "CODEBOOK_EVENTOS_V1_3.md", destination)
    _copy(root / "schemas" / "resolution.schema.json", destination)
    return destination


def prepare_resolver_v2(root: Path = ROOT) -> Path:
    local = root / "_local_no_versionar"
    sheet = local / "DISCREPANCIAS_AI_R2.json"
    if not sheet.exists():
        raise FileNotFoundError(sheet.name)
    destination = local / "ENTREGA_AI_R2"
    _reset(destination)
    _copy(sheet, destination)
    _copy(root / "prompts" / "PROMPT_AI_R2.md", destination)
    _copy(root / "CODEBOOK_EVENTOS_V1_3.md", destination)
    _copy(root / "schemas" / "resolution.schema.json", destination)
    return destination


def prepare_b2(root: Path = ROOT) -> Path:
    local = root / "_local_no_versionar"
    if not (local / "REFERENCE_LOCK.json").exists():
        raise FileNotFoundError("REFERENCE_LOCK.json")
    destination = local / "ENTREGA_B2"
    _reset(destination)
    _copy_as(local / "PAQUETE_AI_A.csv", destination, "PAQUETE_B2.csv")
    _copy(root / "prompts" / "PROMPT_B2_EXTRACTION.md", destination)
    _copy(root / "CODEBOOK_EVENTOS_V1_3.md", destination)
    _copy(root / "schemas" / "baseline_output.schema.json", destination)
    return destination


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["ab", "resolver", "resolver2", "b2"])
    args = parser.parse_args()
    if args.mode == "ab":
        for name, path in prepare_ab().items():
            print(f"{name}: {path}")
    elif args.mode == "resolver":
        print(f"AI_R: {prepare_resolver()}")
    elif args.mode == "resolver2":
        print(f"AI_R2: {prepare_resolver_v2()}")
    else:
        print(f"B2: {prepare_b2()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
