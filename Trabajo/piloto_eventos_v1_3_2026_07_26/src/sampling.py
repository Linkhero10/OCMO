from __future__ import annotations

import hashlib
import re
import unicodedata

import numpy as np
import pandas as pd


CASES = ("DOMINGA", "BOCAMINA", "QUINTERO")


def text_sha256(text: object) -> str:
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()


def _ascii(text: object) -> str:
    normalized = unicodedata.normalize("NFKD", str(text).lower())
    return normalized.encode("ascii", "ignore").decode("ascii")


def prepare_candidates(frame: pd.DataFrame) -> pd.DataFrame:
    df = frame.copy()
    blob = (df["titulo"].fillna("").astype(str) + " " +
            df["contenido_completo"].fillna("").astype(str)).map(_ascii)
    case = pd.Series("", index=df.index, dtype="object")
    case[blob.str.contains(r"\bdominga\b", regex=True)] = "DOMINGA"
    case[blob.str.contains(r"\bbocamina\b|\bcoronel\b.*\b(?:enel|termoelectrica)\b",
                           regex=True)] = "BOCAMINA"
    case[blob.str.contains(r"\bquintero\b|\bpuchuncavi\b|\bventanas\b|\bconcon\b",
                           regex=True)] = "QUINTERO"
    df["caso"] = case

    patterns = [
        r"anunci|presentara|solicitara|planea|proyecta",
        r"permanece|sigue|quedo|continua|paralizad|cerrad|contaminad",
        r"derrame|sismo|sequia|marea roja|incendio|episodio critico",
        r"hace \d+ anos|anos despues|se remonta|desde (?:19|20)\d\d",
        r"marcha|protesta|recurso|fallo|sancion|consulta|fiscaliz",
    ]
    df["difficulty_score"] = sum(
        blob.str.contains(pattern, regex=True).astype(int) for pattern in patterns
    )
    df["text_sha256"] = df["contenido_completo"].map(text_sha256)
    df["year"] = pd.to_numeric(df["fecha_iso"].astype(str).str[:4], errors="coerce")
    return df


def select_documents(
    frame: pd.DataFrame,
    excluded_ids: set[object] | None = None,
    excluded_text_hashes: set[str] | None = None,
    seed: int = 20260726,
) -> pd.DataFrame:
    excluded_ids = excluded_ids or set()
    excluded_text_hashes = excluded_text_hashes or set()
    df = frame.copy()
    if "text_sha256" not in df:
        df["text_sha256"] = df["contenido_completo"].map(text_sha256)
    if "difficulty_score" not in df:
        df["difficulty_score"] = 0
    eligible = df[
        ~df["id"].isin(excluded_ids)
        & ~df["text_sha256"].isin(excluded_text_hashes)
        & df["caso"].isin(CASES)
        & (df["contenido_completo"].fillna("").astype(str).str.len() >= 600)
    ].copy()

    rng = np.random.default_rng(seed)
    eligible["tie_break"] = rng.random(len(eligible))
    selected = []
    for case in CASES:
        pool = eligible[eligible["caso"] == case].copy()
        if len(pool) < 5:
            raise ValueError(f"insufficient_case_documents:{case}:{len(pool)}")
        pool = pool.sort_values(
            ["difficulty_score", "tie_break"], ascending=[False, True]
        )
        selected.append(pool.head(5))
    result = pd.concat(selected, ignore_index=True)
    return result.drop(columns=["tie_break"], errors="ignore")
