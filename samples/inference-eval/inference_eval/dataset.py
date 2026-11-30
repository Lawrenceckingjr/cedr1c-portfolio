# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""Deterministic synthetic dataset: short support-style messages with a category and an urgency label. No real data."""
from __future__ import annotations

import random
from dataclasses import dataclass

CATEGORIES = ("billing", "bug", "feature", "other")
URGENCIES = ("low", "normal", "high")

_STEMS = {
    "billing": ["I was charged twice for my invoice", "Please send a refund for last month", "My payment failed at checkout", "Can I change my billing address"],
    "bug": ["The export button crashes the app", "I get an error when saving", "The page freezes after login", "Search returns the wrong results"],
    "feature": ["It would be great to have dark mode", "Please add a CSV import option", "Can you support single sign-on", "I would like a weekly summary email"],
    "other": ["Where can I find your opening hours", "Thanks for the quick reply yesterday", "Who do I contact about a partnership", "Just saying hello to the team"],
}
_URGENT = ["right now", "this is blocking our launch", "urgent", "production is down"]
_CALM = ["when you have a moment", "no rush", "whenever convenient"]


@dataclass(frozen=True)
class Item:
    text: str
    category: str
    urgency: str


def generate(n: int, seed: int = 7) -> list[Item]:
    """Return n items; the same (n, seed) always gives the same list."""
    if n < 1:
        raise ValueError("n must be at least 1")
    rnd = random.Random(seed)
    items: list[Item] = []
    for _ in range(n):
        category = rnd.choice(CATEGORIES)
        urgency = rnd.choices(URGENCIES, weights=(3, 5, 2))[0]
        tail = rnd.choice(_URGENT) if urgency == "high" else rnd.choice(_CALM) if urgency == "low" else ""
        items.append(Item(f"{rnd.choice(_STEMS[category])} {tail}".strip(), category, urgency))
    return items
