from __future__ import annotations

import argparse
import hashlib
import json
import secrets
import sys
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
sys.path.insert(0, str(ROOT))

from src.packets import build_blind_packets  # noqa: E402
from src.sampling import prepare_candidates, select_documents, text_sha256  # noqa: E402


CORPUS = Path(
    r"D:\Analisis conflictos\01_proyecto_universidad\01_bases_de_datos\03_refiltro_api_qwen_y_base_actual\06_base_actual_fusionada_3742_incluidas.csv"
)
V12_LOCAL = REPO / "Trabajo" / "minipiloto_actos_2026_07_25" / "_local_no_versionar"
LOCAL = ROOT / "_local_no_versionar"
PUBLIC = ROOT / "paquetes"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def excluded_v12() -> tuple[set[object], set[str]]:
    ids: set[object] = set()
    hashes: set[str] = set()
    mapping = V12_LOCAL / "MAPA_CEGAMIENTO_PRIVADO.csv"
    if mapping.exists():
        ids.update(pd.read_csv(mapping)["id"].tolist())
    for name in ["PAQUETE_ANOTADOR_A.csv", "PAQUETE_ENTRENAMIENTO.csv"]:
        path = V12_LOCAL / name
        if path.exists():
            texts = pd.read_csv(path, low_memory=False)["texto_completo"].astype(str)
            hashes.update(texts.map(text_sha256))
    return ids, hashes


def write_public(packet: pd.DataFrame, path: Path) -> None:
    safe = packet.drop(columns=["titulo", "texto_completo"]).copy()
    safe["titulo"] = "(no versionado)"
    safe["texto_completo"] = "(no versionado: usar paquete local autorizado)"
    safe.to_csv(path, index=False, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    LOCAL.mkdir(exist_ok=True)
    PUBLIC.mkdir(exist_ok=True)
    lock_path = ROOT / "SAMPLE_LOCK.json"
    if lock_path.exists() and not args.verify:
        raise RuntimeError("sample_already_locked; use --verify")
    if args.verify:
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        for item in lock["artifacts"]:
            actual = sha(ROOT / item["path"])
            if actual != item["sha256"]:
                raise RuntimeError(f"hash_mismatch:{item['path']}")
        print("SAMPLE LOCK OK")
        return 0

    salts_path = LOCAL / "salts.json"
    salts = {"A": secrets.token_hex(24), "B": secrets.token_hex(24)}
    salts_path.write_text(json.dumps(salts, indent=2), encoding="utf-8")

    frame = prepare_candidates(pd.read_csv(CORPUS, low_memory=False))
    excluded_ids, excluded_hashes = excluded_v12()
    selected = select_documents(frame, excluded_ids, excluded_hashes, seed=20260726)
    packet_a, packet_b, key = build_blind_packets(selected, salts["A"], salts["B"])

    key.to_csv(LOCAL / "BLIND_KEY_DO_NOT_SHARE.csv", index=False, encoding="utf-8")
    packet_a.to_csv(LOCAL / "PAQUETE_AI_A.csv", index=False, encoding="utf-8")
    packet_b.to_csv(LOCAL / "PAQUETE_AI_B.csv", index=False, encoding="utf-8")
    write_public(packet_a, PUBLIC / "PAQUETE_AI_A_SIN_TEXTO.csv")
    write_public(packet_b, PUBLIC / "PAQUETE_AI_B_SIN_TEXTO.csv")

    metadata = selected[["caso", "year", "difficulty_score", "text_sha256"]].copy()
    metadata.insert(0, "sample_row", range(1, len(metadata) + 1))
    metadata.to_csv(ROOT / "MUESTRA_V1_3_SIN_IDENTIFICADORES.csv", index=False,
                    encoding="utf-8")

    artifacts = []
    for rel in ["MUESTRA_V1_3_SIN_IDENTIFICADORES.csv",
                "paquetes/PAQUETE_AI_A_SIN_TEXTO.csv",
                "paquetes/PAQUETE_AI_B_SIN_TEXTO.csv"]:
        path = ROOT / rel
        artifacts.append({"path": rel, "sha256": sha(path)})
    lock = {
        "artifact_type": "ocmo_v1_3_sample_lock",
        "seed": 20260726,
        "corpus_path": str(CORPUS),
        "corpus_sha256": sha(CORPUS),
        "sample_size": 15,
        "excluded_v1_2_ids": len(excluded_ids),
        "excluded_v1_2_text_hashes": len(excluded_hashes),
        "rankings_observed_before_lock": False,
        "adjudications_executed": False,
        "artifacts": artifacts,
    }
    lock_path.write_text(json.dumps(lock, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    print("SAMPLE LOCKED: 15 documents, 5 per case, A/B namespaces disjoint")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
