from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_PARTS = {"_local_no_versionar", "__pycache__", ".pytest_cache"}
EXCLUDED_FILES = {"MANIFEST.json", "EXPERIMENT_LOCK.json"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def freeze(root: Path = ROOT) -> tuple[Path, Path]:
    artifacts = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if not path.is_file() or set(relative.parts) & EXCLUDED_PARTS:
            continue
        if path.name in EXCLUDED_FILES:
            continue
        artifacts.append({
            "path": relative.as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
        })

    manifest = {
        "artifact_type": "ocmo_v1_3_public_manifest",
        "generated_on": str(date.today()),
        "private_material_included": False,
        "artifacts": artifacts,
    }
    manifest_path = root / "MANIFEST.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    lock = {
        "artifact_type": "ocmo_v1_3_experiment_lock",
        "manifest_path": manifest_path.name,
        "manifest_sha256": sha256(manifest_path),
        "sample_lock_path": "SAMPLE_LOCK.json",
        "sample_lock_sha256": sha256(root / "SAMPLE_LOCK.json"),
        "sample_locked": True,
        "adjudications_executed": False,
        "reference_locked": False,
        "baselines_executed": False,
        "human_validation_claimed": False,
        "design_changed_after_sample_lock": False,
    }
    lock_path = root / "EXPERIMENT_LOCK.json"
    lock_path.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return manifest_path, lock_path


if __name__ == "__main__":
    manifest, lock = freeze()
    print(f"MANIFEST: {manifest}")
    print(f"LOCK: {lock}")

