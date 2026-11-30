# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""Mock classifiers used by the demo server. Rule-based and deterministic: none of these is a learned model."""
from __future__ import annotations

from typing import Callable

Prediction = tuple[str, str, float]   # category, urgency, confidence

_CATEGORY_WORDS = {
    "billing": ("charged", "refund", "invoice", "payment", "billing"),
    "bug": ("crash", "error", "freezes", "wrong", "broken"),
    "feature": ("would be great", "please add", "support single", "would like"),
}
_HIGH = ("urgent", "right now", "blocking", "production is down")
_LOW = ("no rush", "when you have a moment", "whenever convenient")


def keyword(text: str) -> Prediction:
    """A simple keyword rule set: usually right on the synthetic data, and says how sure it is."""
    t = text.lower()
    category, hits = "other", 0
    for name, words in _CATEGORY_WORDS.items():
        n = sum(w in t for w in words)
        if n > hits:
            category, hits = name, n
    urgency = "high" if any(w in t for w in _HIGH) else "low" if any(w in t for w in _LOW) else "normal"
    return category, urgency, 0.9 if hits else 0.5


def always_urgent(text: str) -> Prediction:
    """Deliberately broken model: used to prove the evaluator reports a bad model as a failure."""
    return "other", "high", 0.99


MODELS: dict[str, Callable[[str], Prediction]] = {"keyword": keyword, "always-urgent": always_urgent}
