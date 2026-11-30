# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""Evaluate any HTTP classifier that speaks the /v1/classify contract against a deterministic synthetic dataset.

Exit codes: 0 = quality bar met, 1 = quality bar not met, 2 = could not evaluate (no successful responses).
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from . import metrics
from .dataset import CATEGORIES, URGENCIES, Item, generate


def _call(url: str, item: Item, timeout: float) -> dict[str, Any]:
    req = urllib.request.Request(url + "/v1/classify", data=json.dumps({"text": item.text}).encode(), headers={"Content-Type": "application/json"})
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read())
        return {"ok": True, "ms": (time.perf_counter() - start) * 1000, "category": body["category"], "urgency": body["urgency"]}
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, OSError) as exc:
        return {"ok": False, "ms": (time.perf_counter() - start) * 1000, "error": type(exc).__name__}


def run(url: str, n: int = 200, concurrency: int = 4, timeout: float = 5.0, seed: int = 7, min_accuracy: float = 0.8) -> dict[str, Any]:
    items = generate(n, seed)
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=max(1, concurrency)) as pool:
        results = list(pool.map(lambda it: _call(url, it, timeout), items))
    wall = time.perf_counter() - started
    good = [(it, r) for it, r in zip(items, results, strict=True) if r["ok"]]
    report: dict[str, Any] = {"url": url, "requested": n, "succeeded": len(good), "failed": n - len(good), "wall_s": round(wall, 3), "seed": seed,
                              "errors": dict(sorted({e: sum(1 for r in results if r.get("error") == e) for e in {r.get("error") for r in results if not r["ok"]}}.items()))}
    if not good:
        report.update(passed=False, reason="no successful responses")
        return report
    cat_t, cat_p = [it.category for it, _ in good], [r["category"] for _, r in good]
    urg_t, urg_p = [it.urgency for it, _ in good], [r["urgency"] for _, r in good]
    lat = [r["ms"] for _, r in good]
    report.update(
        category_accuracy=round(metrics.accuracy(cat_t, cat_p), 4), category_macro_f1=round(metrics.macro_f1(cat_t, cat_p, CATEGORIES), 4),
        urgency_accuracy=round(metrics.accuracy(urg_t, urg_p), 4), urgency_confusion=metrics.confusion(urg_t, urg_p, URGENCIES),
        latency_ms={"p50": round(metrics.percentile(lat, 50), 2), "p95": round(metrics.percentile(lat, 95), 2), "p99": round(metrics.percentile(lat, 99), 2)},
        throughput_per_s=round(len(good) / wall, 1) if wall > 0 else None, min_accuracy=min_accuracy)
    report["passed"] = report["category_accuracy"] >= min_accuracy and report["urgency_accuracy"] >= min_accuracy and report["failed"] == 0
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Evaluate an HTTP classifier on a synthetic dataset.")
    ap.add_argument("--url", required=True, help="base URL, e.g. http://127.0.0.1:18088")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--timeout", type=float, default=5.0)
    ap.add_argument("--min-accuracy", type=float, default=0.8, help="both accuracies must reach this, with zero failed requests")
    ap.add_argument("--out", help="write the JSON report here")
    a = ap.parse_args(argv)
    report = run(a.url, a.n, a.concurrency, a.timeout, min_accuracy=a.min_accuracy)
    text = json.dumps(report, indent=2)
    if a.out:
        with open(a.out, "w") as fh:
            fh.write(text + "\n")
    print(text)
    if "category_accuracy" not in report:
        return 2
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
