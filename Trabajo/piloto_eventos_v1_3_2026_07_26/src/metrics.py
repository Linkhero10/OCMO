from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
import math

import numpy as np
from scipy.optimize import linear_sum_assignment


GATES = {
    "detection_f1": (0.75, 0.60),
    "type_alpha": (0.67, 0.50),
    "class_alpha": (0.67, 0.50),
    "date_accuracy": (0.80, 0.60),
    "coref_conll": (0.65, 0.50),
}


def classify_gate(metric: str, value: float, n: int, minimum_n: int = 10) -> str:
    """OBSOLETA para decidir puertas. Usar `classify_gate_interval`.

    Clasifica por estimacion puntual, que es justo lo que la correccion 2 de la
    adenda v1.3.1 prohibe: con n = 15 un punto puede caer sobre el corte mientras
    el intervalo cruza la frontera. Se conserva porque el punto sigue siendo
    **descriptivo** y las pruebas lo cubren, pero no debe cablearse al scoring.
    """
    if n < minimum_n or math.isnan(value):
        return "NOT_EVALUABLE"
    go, stop = GATES[metric]
    if value >= go:
        return "GO"
    if value < stop:
        return "STOP"
    return "INTERMEDIATE"


def classify_gate_interval(
    metric: str,
    *,
    point: float,
    lower: float,
    upper: float,
    n: int,
    minimum_n: int = 10,
) -> str:
    """Classify only when the full interval supports GO or STOP.

    Point estimates remain descriptive. Crossing either decision boundary is
    intermediate uncertainty, not missing data.
    """
    values = (point, lower, upper)
    if n < minimum_n or any(math.isnan(value) for value in values):
        return "NOT_EVALUABLE"
    go, stop = GATES[metric]
    if lower >= go:
        return "GO"
    if upper < stop:
        return "STOP"
    return "INTERMEDIATE"


def detection_f1(matched: int, total_a: int, total_b: int) -> dict[str, float]:
    precision = matched / total_b if total_b else 0.0
    recall = matched / total_a if total_a else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": round(precision, 6), "recall": round(recall, 6),
            "f1": round(f1, 6)}


def alpha_nominal(left: Sequence[object], right: Sequence[object]) -> float:
    if len(left) != len(right):
        raise ValueError("alpha_lengths_differ")
    if not left:
        return float("nan")
    observed = sum(a != b for a, b in zip(left, right)) / len(left)
    values = list(left) + list(right)
    if len(values) <= 2:
        return float("nan")
    counts = Counter(values)
    n = len(values)
    agreement = sum(count * (count - 1) for count in counts.values()) / (n * (n - 1))
    expected = 1 - agreement
    if expected == 0:
        return float("nan")
    return round(1 - observed / expected, 6)


def date_accuracy(left: Sequence[object], right: Sequence[object], tolerance_days: int = 7) -> float:
    if len(left) != len(right):
        raise ValueError("date_lengths_differ")
    if not left:
        return float("nan")
    a = np.asarray(left, dtype="datetime64[D]")
    b = np.asarray(right, dtype="datetime64[D]")
    return float(np.mean(np.abs((a - b).astype(int)) <= tolerance_days))


def _muc(key: list[set[str]], response: list[set[str]]) -> tuple[float, float, float]:
    def score(source, target):
        numerator = denominator = 0
        for cluster in source:
            denominator += len(cluster) - 1
            parts = sum(bool(cluster & other) for other in target)
            numerator += len(cluster) - parts
        return numerator / denominator if denominator else 1.0
    recall = score(key, response)
    precision = score(response, key)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1


def _b3(key: list[set[str]], response: list[set[str]]) -> tuple[float, float, float]:
    key_map = {mention: cluster for cluster in key for mention in cluster}
    response_map = {mention: cluster for cluster in response for mention in cluster}
    mentions = set(key_map) & set(response_map)
    if not mentions:
        return 0.0, 0.0, 0.0
    precision = np.mean([
        len(key_map[m] & response_map[m]) / len(response_map[m]) for m in mentions
    ])
    recall = np.mean([
        len(key_map[m] & response_map[m]) / len(key_map[m]) for m in mentions
    ])
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return float(precision), float(recall), float(f1)


def _ceaf(key: list[set[str]], response: list[set[str]]) -> tuple[float, float, float]:
    if not key or not response:
        return 0.0, 0.0, 0.0
    matrix = np.zeros((len(key), len(response)))
    for i, left in enumerate(key):
        for j, right in enumerate(response):
            matrix[i, j] = 2 * len(left & right) / (len(left) + len(right))
    rows, columns = linear_sum_assignment(-matrix)
    similarity = matrix[rows, columns].sum()
    precision = similarity / len(response)
    recall = similarity / len(key)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return float(precision), float(recall), float(f1)


def coreference_metrics(
    key: Sequence[set[str]], response: Sequence[set[str]]
) -> dict[str, object]:
    key_sets, response_sets = list(key), list(response)
    muc = _muc(key_sets, response_sets)
    b3 = _b3(key_sets, response_sets)
    ceaf = _ceaf(key_sets, response_sets)
    conll = (muc[2] + b3[2] + ceaf[2]) / 3
    return {
        "MUC": tuple(round(value, 6) for value in muc),
        "B3": tuple(round(value, 6) for value in b3),
        "CEAF_phi4": tuple(round(value, 6) for value in ceaf),
        "CoNLL_F1": round(conll, 6),
    }


def bootstrap_mean_ci(
    values_by_document: Mapping[str, float], seed: int = 20260726,
    replicates: int = 2000,
) -> tuple[float, float, float]:
    values = np.asarray(list(values_by_document.values()), dtype=float)
    if not len(values):
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    samples = rng.choice(values, size=(replicates, len(values)), replace=True).mean(axis=1)
    return tuple(round(float(value), 6) for value in
                 (values.mean(), np.quantile(samples, 0.025), np.quantile(samples, 0.975)))


def global_decision(
    gates: Mapping[str, str],
    baseline_beats_b0: bool | str | None,
) -> str:
    """Decision global del piloto.

    `baseline_beats_b0` es **trivalente**, no booleano:

      * `True`  - se demostro que algun baseline automatico supera a los triviales.
      * `False` - se demostro que ninguno lo supera. El diseno manda `STOP`.
      * `"NOT_EVALUABLE"` o `None` - no se pudo determinar: baselines no ejecutados,
        abstenidos por encima de lo tolerable o metrica indefinida.

    El tercer caso existe porque tratarlo como `False` convertia una **ausencia de
    medicion** en un veredicto terminal, y bajo la correccion 3 de la adenda v1.3.1
    un segundo `STOP` archiva la operacionalizacion. Una puerta no evaluable nunca
    sentencia: no puede dar `STOP` ni contribuir a `GO`, de modo que cae en
    `REVISE_ONCE`, que es lo que el diseno prescribe para lo no evaluable.
    """
    baseline_evaluable = baseline_beats_b0 is True or baseline_beats_b0 is False
    if gates.get("detection_f1") == "STOP" or gates.get("type_alpha") == "STOP":
        return "STOP"
    if gates.get("coref_conll") == "STOP":
        return "STOP"
    if baseline_evaluable and not baseline_beats_b0:
        return "STOP"
    if not baseline_evaluable:
        return "REVISE_ONCE"
    if gates.get("detection_f1") == "GO" and gates.get("type_alpha") == "GO" and (
        gates.get("coref_conll") in {"GO", "INTERMEDIATE"}
    ) and (
        gates.get("class_alpha") == "GO" or gates.get("date_accuracy") == "GO"
    ):
        return "GO"
    return "REVISE_ONCE"
