# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""Evaluation maths: accuracy, per-class and macro F1, confusion matrix, and nearest-rank latency percentiles."""
from __future__ import annotations

import math
from collections import Counter
from typing import Sequence


def accuracy(y_true: Sequence[str], y_pred: Sequence[str]) -> float:
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must be the same length")
    if not y_true:
        raise ValueError("no samples")
    return sum(t == p for t, p in zip(y_true, y_pred, strict=True)) / len(y_true)


def confusion(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str]) -> dict[str, dict[str, int]]:
    counts = Counter(zip(y_true, y_pred, strict=True))
    return {t: {p: counts[(t, p)] for p in labels} for t in labels}


def f1_per_class(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str]) -> dict[str, float]:
    out: dict[str, float] = {}
    for label in labels:
        tp = sum(t == label and p == label for t, p in zip(y_true, y_pred, strict=True))
        fp = sum(t != label and p == label for t, p in zip(y_true, y_pred, strict=True))
        fn = sum(t == label and p != label for t, p in zip(y_true, y_pred, strict=True))
        denom = 2 * tp + fp + fn
        out[label] = (2 * tp / denom) if denom else 0.0
    return out


def macro_f1(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str]) -> float:
    per = f1_per_class(y_true, y_pred, labels)
    return sum(per.values()) / len(per)


def percentile(values: Sequence[float], q: float) -> float:
    """Nearest-rank percentile (q in 0..100). Raises on empty input rather than inventing a number."""
    if not values:
        raise ValueError("no values")
    if not 0 <= q <= 100:
        raise ValueError("q must be between 0 and 100")
    ordered = sorted(values)
    rank = max(1, math.ceil(q / 100 * len(ordered)))
    return ordered[rank - 1]
