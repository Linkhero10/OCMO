from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
MANIFEST_NAME = "MANIFEST_V1_3_1.json"
LOCK_NAME = "EXPERIMENT_LOCK_V1_3_1.json"
EXCLUDED_PARTS = {"_local_no_versionar", "__pycache__", ".pytest_cache"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def freeze(root: Path = ROOT) -> tuple[Path, Path]:
    artifacts = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if not path.is_file() or set(relative.parts) & EXCLUDED_PARTS:
            continue
        if path.name in {MANIFEST_NAME, LOCK_NAME}:
            continue
        artifacts.append({
            "path": relative.as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
        })

    addendum = REPO / "_FARO/designs/OCMO_V1_3_1_ADDENDUM_PRE_ADJUDICACION_2026_07_26.md"
    manifest = {
        "artifact_type": "ocmo_v1_3_1_public_manifest",
        "generated_on": str(date.today()),
        "private_material_included": False,
        "pre_adjudication_revision": True,
        "artifacts": artifacts,
    }
    manifest_path = root / MANIFEST_NAME
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    # `sample_unchanged` se COMPRUEBA contra el hash que registro el lock de v1.3.
    # Antes era la constante True: un sello que no puede fallar no es un sello, y
    # justamente esa afirmacion es la que sostiene que la revision es preadjudicacion
    # y no un cambio de muestra encubierto.
    parent_lock_path = root / "EXPERIMENT_LOCK.json"
    parent_lock = json.loads(parent_lock_path.read_text(encoding="utf-8"))
    sample_sha = sha256(root / "SAMPLE_LOCK.json")
    sample_unchanged = sample_sha == parent_lock.get("sample_lock_sha256")

    lock = {
        "artifact_type": "ocmo_v1_3_1_experiment_lock",
        "parent_lock_path": "EXPERIMENT_LOCK.json",
        "parent_lock_sha256": sha256(parent_lock_path),
        "manifest_path": MANIFEST_NAME,
        "manifest_sha256": sha256(manifest_path),
        "addendum_path": str(addendum.relative_to(REPO)).replace("\\", "/"),
        "addendum_sha256": sha256(addendum),
        "sample_lock_path": "SAMPLE_LOCK.json",
        "sample_lock_sha256": sample_sha,
        "sample_unchanged": sample_unchanged,
        "sample_locked": True,
        "pre_adjudication_revision": True,
        "design_changed_after_sample_lock": True,
        "adjudications_executed": False,
        "reference_locked": False,
        "baselines_executed": False,
        "human_validation_claimed": False,
    }
    lock_path = root / LOCK_NAME
    lock_path.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return manifest_path, lock_path


if __name__ == "__main__":
    manifest, lock = freeze()
    print(f"MANIFEST: {manifest}")
    print(f"LOCK: {lock}")
