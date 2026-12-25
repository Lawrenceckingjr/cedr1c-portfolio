# The Second Draft: benchmark method and paired results

This page describes one internal development benchmark, run on 25 December 2026, and everything needed to check the figures shown in the film. It is not a contest result and it does not predict one.

## What was compared

The same local system was asked to write optimization programs under two versions of its instructions:

- **Existing prompt (baseline):** the instructions the system already used.
- **With the checklist:** the same instructions plus a short engineering checklist.

The text of the checklist and of the prompts is not published.

## Design, frozen before the run

| Item | Value |
|---|---|
| Runs | 24 paired generation runs: 12 on each of two problem families |
| Problem families | Two synthetic families written for this test: mixed-service assignment, and machine scheduling with precedence constraints |
| Budget | Exactly two completed generation calls per approach per run. The second call is a guided repair if the first draft failed the public check, otherwise an independent alternative |
| Selection | The same rule for both approaches: among drafts that pass the public check, keep the one with the best objective on the public input; if neither passes, fall back to the first draft. The choice is made before any reserved input is scored |
| Reserved inputs | Three per family, six in all. Their seeds were reserved before development. The same six are used in every run. All six reference solutions were proven optimal with an exact solver |
| Scoring | The selected program is scored from 0 to 1 on its family's three reserved inputs and the three scores are averaged. A selection that failed the public check counts as 0 |
| Primary measure | The mean of the two family means (families weighted equally) |
| Time limit | 60 seconds per solver instance |
| Decision rule | Keep the checklist only if the primary measure is higher with it |
| Where | One local workstation, one local model. No cloud inference |

## Results

Computed from the rounded per-run rows in [`data/second_draft_pairs.csv`](../../data/second_draft_pairs.csv).

| Local measure | Existing prompt | With the checklist |
|---|---:|---:|
| Assignment family mean | 0.5502 | 0.8788 |
| Scheduling family mean | 0.4049 | 0.6461 |
| **Family-balanced mean (primary)** | **0.4775** | **0.7624** |
| Zero-score selections | 10 of 24 | 4 of 24 |
| Selections with a score above zero | 14 of 24 | 20 of 24 |
| Completed generation calls | 48 | 48 |
| Model hours | 1.004 | 1.034 |

- **Pair by pair:** the checklist scored higher in 18 runs, lower in 3 and the same in 3. By family: assignment 10 higher, 1 lower, 1 tie; scheduling 8 higher, 2 lower, 2 ties.
- **The three losses:** assignment run 2 (0.9191 against 0.9144), and scheduling runs 8 and 9, where the baseline scored 1.0000 and the checklist scored 0.0000.
- **Where both scored above zero (12 pairs):** 0.7884 for the existing prompt and 0.9281 with the checklist. These 12 pairs are a subset of the same experiment, not a separate one.
- **Sign test:** an exact two-sided sign test on the 21 untied pairs gives p = 0.0015. Read it as a description of this sample. The 24 runs share six reserved inputs, so they are not 24 independent problems. On its own the scheduling family (8 to 2) is not significant.
- **First drafts only (diagnostic, not the primary measure):** 15 of 24 first drafts passed the public check with the checklist and 11 of 24 without. Counting a failed first draft as zero, the first-draft means were 0.4969 and 0.3648. Paired: 11 higher, 5 lower, 8 ties.
- **Restart sensitivity:** one scheduling run had drafts completed after the engine was restarted (see below). Leaving that run out, and still weighting the families equally, gives 0.4516 and 0.7463. The direction is the same.

About 3% more model time was used with the checklist (1.034 against 1.004 model hours).

## The interruption during the run

With 92 of the 96 drafts complete, the local inference engine crashed. The saved state kept all 92; none was lost or duplicated. The supervisor did not restart the job, because it was waiting for one exit code and the job returned another. The engine was down for 23 minutes 19 seconds until it was started by hand. The remaining drafts were then completed from the saved state. In all, 96 distinct drafts were completed and two interrupted attempts were re-issued once each.

The supervisor was fixed afterwards and passes its simulated tests. It has not yet been through a real crash, so automatic recovery is **tested, not verified live**.

## The earlier trial, and why its headline was withdrawn

An earlier trial the same night used two families the system had already practised on. Its report led with the first drafts: 21 of 24 passed the public check with the checklist against 4 of 24 without, and it recommended switching the checklist on.

Two things were wrong with that. The plan, written before the trial, named the **selected** program as the result that counts, not the first draft. And the two approaches had not used the same number of model calls: 27 with the checklist and 44 without. On the planned measure the checklist was ahead in 14 pairs, behind in 5 and level in 5 (exact sign test p = 0.064, not significant), and with unequal calls even that is descriptive only. Where both approaches scored above zero, the baseline's programs were slightly better. Two reused families cannot show that a change carries over to new problems.

The recommendation was pulled back and the matched test above was designed in its place.

## What this does not show

- It does not show a contest ranking or a score on any official problem set. The effect of the checklist there has not been measured.
- It says nothing about a five-minute time limit. Everything here ran at 60 seconds.
- Two problem families and six reserved inputs are a small sample. New local tasks do not prove the model has never seen similar public problems.
- The checkers were written by the project. They were checked against brute-force search and independent evaluators, and caught seven of seven deliberately broken programs, but they are not an outside audit.
- No claim is made about inference speed, cost, or statistical generalization.

## What changed afterwards

The checklist became the default on 25 December 2026. A check on the live code confirmed it appears exactly once in the first prompt of each of eight test problems, and six of six focused tests pass. The full test suite was not run. This check shows what the software sends to the model. It says nothing about what score comes back. Existing champions were left as they were and training stayed stopped.

## Recompute the figures

```python
import csv, statistics as st
rows = list(csv.DictReader(open("data/second_draft_pairs.csv")))
def col(family, name):
    return [float(r[name]) for r in rows if r["family"] == family]
for name in ("baseline", "checklist"):
    a, s = col("assignment", name), col("scheduling", name)
    print(name, round(st.mean(a), 4), round(st.mean(s), 4), round((st.mean(a) + st.mean(s)) / 2, 4), (a + s).count(0))
wins = sum(float(r["checklist"]) > float(r["baseline"]) for r in rows)
losses = sum(float(r["checklist"]) < float(r["baseline"]) for r in rows)
print(wins, losses, len(rows) - wins - losses)
```

Expected output:

```
baseline 0.5502 0.4049 0.4775 10
checklist 0.8788 0.6461 0.7624 4
18 3 3
```

The CSV holds one row per run: the family, the run number, and the selected program's score under each approach, rounded to four decimals. The published means are computed from these rounded rows, which is why the private report's unrounded means differ in the last digit (0.4776 and 0.7625).
