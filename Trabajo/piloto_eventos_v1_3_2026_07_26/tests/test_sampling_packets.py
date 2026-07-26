import pandas as pd
import py_compile
from pathlib import Path
import warnings

from src.packets import build_blind_packets
from src.sampling import prepare_candidates, select_documents


def test_build_script_compiles():
    script = Path(__file__).resolve().parents[1] / "scripts" / "build_pilot.py"
    py_compile.compile(str(script), doraise=True)


def test_candidate_regexes_emit_no_user_warnings():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        prepare_candidates(frame_fixture())
    assert not [item for item in caught if issubclass(item.category, UserWarning)]


def frame_fixture():
    rows = []
    doc_id = 1
    for case, token in [("DOMINGA", "Dominga"), ("BOCAMINA", "Bocamina"),
                        ("QUINTERO", "Quintero")]:
        for i in range(8):
            rows.append({
                "id": doc_id,
                "caso": case,
                "titulo": f"{token} noticia {i}",
                "fecha_iso": f"20{10 + i:02d}-01-01",
                "dominio_fuente": "example.cl",
                "contenido_completo": (
                    f"{token}: vecinos anunciaron una marcha. "
                    f"La planta permanece cerrada desde 20{10 + i:02d}. " * 20
                ),
                "difficulty_score": i,
            })
            doc_id += 1
    return pd.DataFrame(rows)


def test_selection_is_15_balanced_and_excludes_v12():
    selected = select_documents(frame_fixture(), excluded_ids={1, 2, 3}, seed=20260726)
    assert len(selected) == 15
    assert selected.groupby("caso").size().to_dict() == {
        "DOMINGA": 5, "BOCAMINA": 5, "QUINTERO": 5}
    assert not set(selected.id) & {1, 2, 3}


def test_selection_excludes_text_hash_even_with_new_id():
    frame = frame_fixture()
    blocked_text = frame.iloc[4].contenido_completo
    selected = select_documents(
        frame, excluded_ids=set(), excluded_text_hashes={
            __import__("hashlib").sha256(blocked_text.encode("utf-8")).hexdigest()
        }, seed=20260726)
    assert frame.iloc[4].id not in set(selected.id)


def test_packets_contain_same_text_but_disjoint_ids():
    selected = select_documents(frame_fixture(), seed=20260726)
    a, b, key = build_blind_packets(selected, "salt-a", "salt-b")
    assert set(a.uid_documento).isdisjoint(set(b.uid_documento))
    assert sorted(a.text_sha256) == sorted(b.text_sha256)
    assert len(key) == 15
    assert list(a.uid_documento) != list(b.uid_documento)
