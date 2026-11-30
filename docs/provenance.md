# Provenance

How the numbers in this repository were produced and checked, without publishing the private records behind them.

## Where the figures come from
Each figure in [benchmarks.md](benchmarks.md) comes from a recorded run of the named project:

| Evidence id | What it is |
|---|---|
| LG-QUAL-GATES, LG-QUAL-CHECKS | The frozen qualification suite verdict for LeadGate: ten gate result files and their individual checks. |
| LG-QUAL-CR06-CAPACITY, -BURST, -OVERLOAD | The scalability gate: a saturation run, a 5-minute run at the declared burst rate, and a 2x overload run. |
| LG-QUAL-CR07-AI | The AI-reliability gate: a held-out half of a 160-item set with agreement figures between two independent labelers. |
| LG-QUAL-CR04-FAULTS, -RESTORE | The recovery gate: four injected faults and a full database-loss restore. |
| LG-QUAL-CR08-INSTALL | The installation gate: a clean install on a fresh virtual machine. |
| LG-QUAL-CR01-SECURITY | The security gate: the documented advisory exceptions. |
| DF-FINAL-30S-RUN, DF-FINAL-30S-QA, DF-PRIOR-MATCHED-RUN | The final Dragon Forge benchmark run, its quality checks, and the earlier matched run it is compared with. |
| SB-TESTS | The Scope Sheet Builder's automated checks, run against the live source. |

## How a figure gets into this repository
1. A script reads the value from the original record (a field of a result file, or a pattern in a report) and writes it to [../data/benchmarks.json](../data/benchmarks.json). Values are never typed by hand, and rounding and scaling are recorded.
2. Every claim carries its conditions and its caveats.
3. Before this repository was assembled, an acceptance check re-derived every figure from the original records and compared it with the published value, and scanned the documents for numbers that are not in the dataset.
4. The records themselves are kept in a private repository and are not published here. I can walk a reviewer through them on request.

## Corrections made along the way
While preparing these figures I corrected three details that an earlier summary had slightly wrong. The output resolution is 704×384, not 704×382; the clip is assembled from two fresh shots and one reused shot, not three fresh ones; and process-kill evidence for LeadGate comes from the recovery gate, not from the 2,000-lead fault run. The corrected versions are what is published here.
