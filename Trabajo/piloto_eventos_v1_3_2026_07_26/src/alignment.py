from __future__ import annotations

from collections.abc import Mapping, Sequence


def require_bijection(mapping: Mapping[str, str], name: str) -> None:
    if len(mapping) != len(set(mapping.values())):
        raise ValueError(f"{name}_no_biyectivo")


def _mapped(mapping: Mapping[str, str], key: str, name: str) -> str:
    try:
        return mapping[key]
    except KeyError as exc:
        raise ValueError(f"{name}_falta:{key}") from exc


def translate_rows(
    rows: Sequence[Mapping[str, object]],
    doc_map: Mapping[str, str],
    mention_map: Mapping[str, str],
) -> list[dict[str, object]]:
    """Translate B rows and links into A's namespace without silent drops."""
    require_bijection(doc_map, "doc_map")
    require_bijection(mention_map, "mention_map")
    translated: list[dict[str, object]] = []
    for source in rows:
        row = dict(source)
        row["uid_documento"] = _mapped(
            doc_map, str(source["uid_documento"]), "doc_map"
        )
        row["mencion_id"] = _mapped(
            mention_map, str(source["mencion_id"]), "mention_map"
        )
        row["correferencia_con"] = [
            _mapped(mention_map, str(link), "mention_map")
            for link in (source.get("correferencia_con", []) or [])
        ]
        translated.append(row)
    return translated
