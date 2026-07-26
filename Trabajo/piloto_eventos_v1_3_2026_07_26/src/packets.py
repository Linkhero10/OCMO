from __future__ import annotations

import hashlib

import numpy as np
import pandas as pd

from .sampling import text_sha256


def _opaque(prefix: str, doc_id: object, salt: str) -> str:
    digest = hashlib.sha256(f"{salt}|{doc_id}".encode("utf-8")).hexdigest()[:10]
    return f"{prefix}-{digest.upper()}"


def _packet(selected: pd.DataFrame, uid_column: str, salt: str) -> pd.DataFrame:
    seed = int(hashlib.sha256(salt.encode("utf-8")).hexdigest()[:8], 16)
    order = np.random.default_rng(seed).permutation(len(selected))
    source = selected.iloc[order].reset_index(drop=True)
    return pd.DataFrame({
        "uid_documento": source[uid_column],
        "orden": range(1, len(source) + 1),
        "titulo": source["titulo"].astype(str),
        "fecha_publicacion": source["fecha_iso"].astype(str).str[:10],
        "medio": source["dominio_fuente"].fillna("(no registrado)").astype(str),
        "texto_completo": source["contenido_completo"].astype(str),
        "text_sha256": source["contenido_completo"].map(text_sha256),
    })


def build_blind_packets(
    selected: pd.DataFrame, salt_a: str, salt_b: str
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    source = selected.copy()
    source["uid_A"] = [_opaque("O13A", doc_id, salt_a) for doc_id in source["id"]]
    source["uid_B"] = [_opaque("O13B", doc_id, salt_b) for doc_id in source["id"]]
    if source["uid_A"].nunique() != len(source) or source["uid_B"].nunique() != len(source):
        raise ValueError("uid_collision")
    if set(source["uid_A"]) & set(source["uid_B"]):
        raise ValueError("uid_namespaces_overlap")
    packet_a = _packet(source, "uid_A", salt_a)
    packet_b = _packet(source, "uid_B", salt_b)
    key = source[["id", "uid_A", "uid_B", "caso", "text_sha256"]].copy()
    return packet_a, packet_b, key
