import hashlib
import json
from pathlib import Path

from scripts.freeze_package import freeze


def test_manifest_hashes_public_files_and_lock_stays_unexecuted(tmp_path: Path):
    root = tmp_path / "pilot"
    (root / "src").mkdir(parents=True)
    (root / "src" / "model.py").write_text("x = 1\n", encoding="utf-8")
    (root / "SAMPLE_LOCK.json").write_text("{}\n", encoding="utf-8")
    private = root / "_local_no_versionar"
    private.mkdir()
    (private / "secret.csv").write_text("secret", encoding="utf-8")

    manifest_path, lock_path = freeze(root)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    lock = json.loads(lock_path.read_text(encoding="utf-8"))

    assert {item["path"] for item in manifest["artifacts"]} == {
        "SAMPLE_LOCK.json", "src/model.py"
    }
    assert manifest["artifacts"][0]["sha256"] == hashlib.sha256(
        (root / manifest["artifacts"][0]["path"]).read_bytes()).hexdigest()
    assert lock["sample_locked"] is True
    assert lock["adjudications_executed"] is False
    assert lock["reference_locked"] is False
    assert lock["baselines_executed"] is False
    assert lock["human_validation_claimed"] is False

