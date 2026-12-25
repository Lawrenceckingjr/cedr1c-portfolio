# CEDR1C: Engineering with Evidence

**Engineering with evidence. Performance backed by results.**

Measured systems, with their conditions shown next to their numbers.

I am an independent AI systems and automation developer specializing in AI-assisted software engineering, local model deployment, intelligent workflow automation and performance optimization.

My work focuses on turning complex technical concepts into functioning, measurable systems through structured engineering practices, reproducible testing and evidence-driven development.

This portfolio demonstrates practical experience with Linux-based infrastructure, containerized services, REST API integrations, local LLM inference, multimodal AI pipelines, database-backed automation, hardware optimization and failure recovery.

Rather than relying on claims alone, I document system behavior, performance benchmarks, architectural decisions and verified results. I believe software should be evaluated not only by what it can do, but by how reliably it performs, how it handles failure and how effectively it can be maintained.

These independently developed projects showcase my engineering methodology, technical capabilities and approach to solving complex development challenges. Every figure comes from a recorded run, and each one is printed with the conditions it was measured under.

## New: *The Second Draft* documentary (25 December 2026)

**CEDR1C: The Second Draft.** A follow-up to *The Ascension*, about five and a half minutes. Four drafts from the end of a test, the local engine crashed. The saved work survived. The headline from an earlier experiment did not. The film follows the correction and the matched test that replaced it.

- Watch or download the 1080p film and the 45-second vertical cut: [release `second-draft-2026-12`](https://github.com/Lawrenceckingjr/cedr1c-portfolio/releases/tag/second-draft-2026-12) · On the site: [cedr1c.app/#documentary](https://cedr1c.app/#documentary)
- Read: [overview and companion timeline](docs/second-draft/README.md) · [benchmark method and all 24 paired results](docs/second-draft/METHODS.md) · [evidence manifest](docs/second-draft/EVIDENCE_MANIFEST.md) · [transcript](docs/second-draft/TRANSCRIPT.md) · [paired results (CSV)](data/second_draft_pairs.csv)

| Result (25 December 2026) | Read it with this |
|---|---|
| Mean local score **0.4775 to 0.7624** with an engineering checklist added to the prompt | 24 paired runs on two synthetic problem families, equal generation budgets, six shared reserved inputs, 60 seconds per instance. An internal development benchmark. It does not predict a contest placement. |
| Zero-score selections **10 of 24 to 4 of 24** | Same test. The checklist was higher in 18 runs, lower in 3 and level in 3; in two of the losses the baseline scored 1.0000 and the checklist 0.0000. |
| **92 of 96** drafts kept through an engine crash | Recovery was manual and took 23 minutes 19 seconds. Automatic recovery is tested in simulation, not verified on a real crash. |
| **194 of 194** recovered programs given a recorded outcome | 71 champions of synthetic practice families, 121 feasible and kept, 2 infeasible. No result on the main problem set changed. |
| An earlier, better-looking comparison **withdrawn** | It led with the wrong measure and the two approaches had used 27 and 44 model calls. |

The effect of the checklist on any official problem set, and at a five-minute limit, has not been measured.

## *The Ascension* documentary (6 December 2026)

**CEDR1C: The Ascension. Engineering Against the Odds.** A three-minute film about where this work started, the machine it runs on today, what has been verified, and where it goes next: turning capable computers people already own into local intelligence systems.

- Watch or download the 1080p film: [release `ascension-2026-12`](https://github.com/Lawrenceckingjr/cedr1c-portfolio/releases/tag/ascension-2026-12) · On the site: [cedr1c.app/#documentary](https://cedr1c.app/#documentary)
- Read: [overview, chronology and current status](docs/ascension/README.md) · [evidence manifest](docs/ascension/EVIDENCE_MANIFEST.md) · [benchmark method and comparisons](docs/ascension/BENCHMARK_METHOD.md)
- The first documentary, *Engineering Against the Odds* (November 2026), stays available on the site: [cedr1c.app/#documentary](https://cedr1c.app/#documentary)

| Result (6 December 2026) | Read it with this |
|---|---|
| **35 of 36** native engineering qualification tasks | A local 27-billion-parameter model with an open-source agent, offline. Small in-house maintenance tasks; no comparison with a commercial assistant. |
| **40** registered capabilities, **11** verified protected | The project's own acceptance runs, not an external audit. |
| **31 of 31** network-isolation checks | Outbound connections from the protected worker were blocked. |
| **Up to about 100 tokens per second** from a 27B local model | One diagnostic set of 8 requests with speculative decoding (99.5 to 104.8). Other same-day probes had a median of 92. Not a cross-hardware benchmark. |
| **3,258** practice attempts in the school | Self-set exercises, own examiner. A learning-acceleration study did not show a gain. |

The conversion of existing computers is a direction, not a released product.

## What this portfolio demonstrates

| Capability | Where to see it |
|---|---|
| AI systems architecture, local LLM deployment and evaluation | LeadGate: a locally served model classifying leads, scored on a held-out set against a rule-based baseline ([LG-08](docs/benchmarks.md#lg-08)) |
| Multimodal AI integration, AMD ROCm and NVIDIA CUDA, cross-GPU orchestration | Dragon Forge: text-and-image-to-video with audio across two GPUs from different vendors, joined through host memory ([case study](docs/case-studies/dragon-forge.md)) |
| Linux and Docker infrastructure, PostgreSQL, Redis, REST APIs and webhooks, n8n workflow engineering | LeadGate: an HTTPS gateway, queue mode, workers, a database and a notifier, with idempotent delivery ([case study](docs/case-studies/leadgate.md)) |
| Deterministic acceptance testing, negative controls, fault injection | Criteria frozen before results; qualification gates include negative controls demonstrated to detect deliberately introduced faults; faults injected under load ([engineering practices](docs/engineering-practices.md)) |
| Automated failure recovery and reproducible deployment | Recovery drills and a full database restore ([LG-12](docs/benchmarks.md#lg-12), [LG-14](docs/benchmarks.md#lg-14)); installation on a clean virtual machine |
| Performance benchmarking and optimization | Latency percentiles at declared rates, saturation behavior, and the Dragon Forge run time, each with its conditions ([benchmarks](docs/benchmarks.md)) |
| Security-conscious development | Image advisories documented with evidence of reachability; secret-scanned publication |
| Commercial-readiness and scalability qualification | LeadGate qualified inside a declared envelope, with the envelope and its limits stated ([case study](docs/case-studies/leadgate.md)) |
| MCP integrations and human-directed, AI-assisted engineering | How the work is built (below) |
| Technical documentation, resourcefulness and systematic problem-solving | These documents, including the "Engineering Challenges and Resolutions" sections |

## Headline results

| Project | Result | Read it with this |
|---|---|---|
| LeadGate | **122 ms**<br>Acknowledgement latency p99 at 10 leads/s | 10 leads/s for 5 minutes, synthetic leads, one host. Acknowledgement only, not AI completion. Details: [LG-05](docs/benchmarks.md#lg-05) |
| LeadGate | **39.63 leads/s**<br>Sustained throughput, completed leads | 10,000 synthetic leads in one run on one host. Saturation testing identified the system's latency trade-offs (next row). Details: [LG-03](docs/benchmarks.md#lg-03) |
| LeadGate | **3,760 ms**<br>Acknowledgement latency p99 at saturation | Same run as the row above: observed acknowledgement latency under saturation conditions. Not comparable with the 10 leads/s figure. Details: [LG-04](docs/benchmarks.md#lg-04) |
| LeadGate | **107.2 s**<br>Worst recovery after a worker, webhook or Redis fault | Process kill or restart under load. Recovery remained within the 120 s acceptance threshold, with approximately 13 s of remaining margin. Details: [LG-12](docs/benchmarks.md#lg-12) |
| LeadGate | **192.7 s**<br>Full database loss, restore to a processed lead | Whole database volume deleted, then restored from backup. Leads acknowledged after the last backup are lost (50 in this test). Details: [LG-14](docs/benchmarks.md#lg-14) |
| LeadGate | **97.5%**<br>AI category accuracy, held-out half | 97.5% category accuracy across 80 held-out synthetic evaluation items, with labels from two independent labelers; the 2.5% error rate is documented in the limits. Details: [LG-08](docs/benchmarks.md#lg-08) |
| Dragon Forge | **870.8 s**<br>End-to-end wall time | One run on two local GPUs. The first shot was reused, so this is two fresh generations, not three. Details: [DF-01](docs/benchmarks.md#df-01) |
| Dragon Forge | **1,803 frames**<br>Assembled clip frame count | A 30.05 s clip at 60 fps and 704×384. Known audio and cut artifacts are listed in the case study. Details: [DF-03](docs/benchmarks.md#df-03) |
| Scope Sheet Builder | **12 checks**<br>Automated checks passing | The logic of a browser tool: rounding, bad dates, bad prices, empty input. Details: [SB-01](docs/benchmarks.md#sb-01) |

Every claim, with all of its conditions and caveats, is in [docs/benchmarks.md](docs/benchmarks.md). The machine-readable version is [data/benchmarks.json](data/benchmarks.json).

## The projects

| Project | What it is | Read |
|---|---|---|
| **LeadGate** | A self-hosted lead-intake service on n8n: validate, de-duplicate, score, classify with an optional local AI model, store, notify, and recover from component failures. | [Case study](docs/case-studies/leadgate.md) |
| **Dragon Forge** | A local text-and-image-to-video pipeline benchmark: a 30-second, 60 fps, three-shot clip on a consumer AMD GPU with a second GPU for helper roles. | [Case study](docs/case-studies/dragon-forge.md) |
| **Scope Sheet Builder** | A browser tool that writes a project scope and a payment schedule that adds up to the cent. It is live: [cedr1c.app/scope-builder](https://cedr1c.app/scope-builder). | [Case study](docs/case-studies/scope-sheet-builder.md) |
| **inference-eval** (code sample) | A dependency-free model server and evaluator with tests, including a deliberately broken model that must be reported as a failure. | [samples/inference-eval](samples/inference-eval/README.md) |

![LeadGate architecture: a sender posts to a gateway, a queue and workers; results go to Postgres, notifications, a recovery sweeper and backups](docs/diagrams/leadgate-architecture.svg)


## Check it in five minutes

1. **Run the sample's tests.** They need no installs, only Python 3.10 or newer (tested on 3.12):
   ```bash
   cd samples/inference-eval
   python3 -m unittest discover -s tests -v
   ```
2. **Run the sample end to end** (a mock model server and an evaluator that grades it):
   ```bash
   python3 -m inference_eval.server --port 18088 & SERVER=$!
   sleep 1
   python3 -m inference_eval.evaluate --url http://127.0.0.1:18088 --n 200   # exit code 0
   kill $SERVER
   ```
3. **Skim the headline results** above, then read one case study, including its "Engineering Challenges and Resolutions" section.

## How this work was built

- **Independent research and development.** These projects were started and directed by me to explore ideas, test them against criteria set in advance and document the results.
- **AI-assisted engineering, human-directed.** My development methodology combines AI-assisted implementation with human-directed architecture, requirements definition, acceptance criteria, engineering review and empirical verification. I use Claude Code as an engineering tool within a structured development environment designed to detect defects, enforce constraints and validate results. AI assistance is part of the method, and the case studies say where it mattered. Much of the code and documentation was written by the assistant under that direction and review.
- **Mock versus real.** LeadGate's throughput figures used stand-in enrichment and notification services. Its AI figures used a real local model on one GPU, its install figures a real fresh virtual machine. Dragon Forge used real local model runs. The code sample uses mock rule-based models and synthetic data and says so.
- **Limits in one place.** Deployment scope, licensing restrictions, single-machine conditions and known defects are collected in [docs/limitations.md](docs/limitations.md) and in each case study.

More on my role and what the work shows: [docs/skills-and-role.md](docs/skills-and-role.md).

## Technical Operating Boundaries

The short version is in [docs/limitations.md](docs/limitations.md). The two that matter most: the LeadGate figures are from synthetic data on a single machine, and licensing terms for one of its components restrict commercial use, so none of this is an offer of a product.

## How the evidence is handled

Criteria were fixed before testing, qualification gates include negative controls demonstrated to detect deliberately introduced faults, results are tied to the code that produced them, and failures are kept rather than erased. See [docs/engineering-practices.md](docs/engineering-practices.md) and [docs/provenance.md](docs/provenance.md).

## Licence and contact

Copyright © 2026 CEDR1C. All rights reserved. Reading this work and running the sample locally to evaluate it is welcome. Copying or redistributing it, commercial use, derivative works, and use as AI-training or dataset material need written permission. Nothing here is open-source licensed. See [LICENSE](LICENSE).

Contact: contact@cedr1c.app · Site: [cedr1c.app](https://cedr1c.app)
