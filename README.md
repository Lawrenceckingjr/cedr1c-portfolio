# CEDR1C portfolio

**Measured systems, with their limits shown next to their numbers.**

I am an independent developer who builds small, tested software and automation. This repository is a short tour of three self-directed projects and one runnable code sample. Every figure comes from a recorded run, and each one is printed with the conditions it was measured under and the caveats that go with it. Nothing here is client work.

## What this repository is meant to show

- **I build against criteria fixed before the result is known**, and I test every check by trying to make it fail.
- **I print the limits next to the numbers**: what was synthetic, what was mocked, what failed on the way, and what I did not measure.
- **I can take a system from design to evidence**: architecture, the fault and recovery behaviour, and a plain statement of what the results do and do not show.

## Headline results

| Project | Result | Read it with this |
|---|---|---|
| LeadGate | **122 ms**<br>Acknowledgement latency p99 at 10 leads/s | 10 leads/s for 5 minutes, synthetic leads, one host. Acknowledgement only, not AI completion. Details: [LG-05](docs/benchmarks.md#lg-05) |
| LeadGate | **39.63 leads/s**<br>Sustained throughput, completed leads | 10,000 synthetic leads in one run on one host. Acknowledgements were slow at this rate (next row). Details: [LG-03](docs/benchmarks.md#lg-03) |
| LeadGate | **3,760 ms**<br>Acknowledgement latency p99 at saturation | Same run as the row above: what clients see when driving it flat out. Not comparable with the 10 leads/s figure. Details: [LG-04](docs/benchmarks.md#lg-04) |
| LeadGate | **107.2 s**<br>Worst recovery after a worker, webhook or Redis fault | Process kill or restart under load. The bound was 120 s, so the margin is thin. Details: [LG-12](docs/benchmarks.md#lg-12) |
| LeadGate | **192.7 s**<br>Full database loss, restore to a processed lead | Whole database volume deleted, then restored from backup. Leads acknowledged after the last backup are lost (50 in this test). Details: [LG-14](docs/benchmarks.md#lg-14) |
| LeadGate | **97.5%**<br>AI category accuracy, held-out half | 80 held-out synthetic items, labels from two independent labelers. About 2.5 in 100 were still wrong. Details: [LG-08](docs/benchmarks.md#lg-08) |
| Dragon Forge | **870.8 s**<br>End-to-end wall time | One run on two local GPUs. The first shot was reused, so this is two fresh generations, not three. Details: [DF-01](docs/benchmarks.md#df-01) |
| Dragon Forge | **1,803 frames**<br>Assembled clip frame count | A 30.05 s clip at 60 fps and 704×384. Known audio and cut artifacts are listed in the case study. Details: [DF-03](docs/benchmarks.md#df-03) |
| Scope Sheet Builder | **12 checks**<br>Automated checks passing | The logic of a small browser tool: rounding, bad dates, bad prices, empty input. Details: [SB-01](docs/benchmarks.md#sb-01) |

Every claim, with all of its conditions and caveats, is in [docs/benchmarks.md](docs/benchmarks.md). The machine-readable version is [data/benchmarks.json](data/benchmarks.json).

## The projects

| Project | What it is | Read |
|---|---|---|
| **LeadGate** | A self-hosted lead-intake service on n8n: validate, de-duplicate, score, classify with an optional local AI model, store, notify, and recover from component failures. | [Case study](docs/case-studies/leadgate.md) |
| **Dragon Forge** | A local text-and-image-to-video pipeline benchmark: a 30-second, 60 fps, three-shot clip on a consumer AMD GPU with a second GPU for helper roles. | [Case study](docs/case-studies/dragon-forge.md) |
| **Scope Sheet Builder** | A small browser tool that writes a project scope and a payment schedule that adds up to the cent. It is live: [cedr1c.app/scope-builder](https://cedr1c.app/scope-builder). | [Case study](docs/case-studies/scope-sheet-builder.md) |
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
3. **Skim the headline results** below, then read one case study, including its "What went wrong" section.

## Who built what (please read)

- **Self-directed.** All of these projects were started and directed by me to learn, to test ideas and to show how I work. None was built for a client, none has customers, and there are no testimonials.
- **AI-assisted.** Most of the code and documentation was written with an AI coding assistant (Claude Code). My part is the goals and acceptance criteria, the review, the test design, running the checks, and deciding what is good enough to keep. The case studies say where that mattered.
- **Mock versus real.** LeadGate's throughput figures used stand-in enrichment and notification services. Its AI figures used a real local model on one GPU, its install figures a real fresh virtual machine. Dragon Forge used real local model runs. The code sample uses mock rule-based models and synthetic data and says so.
- **Not in production for anyone else.** LeadGate and Dragon Forge are not deployed for any customer. The only live thing is the static CEDR1C website and the Scope Sheet Builder on it.
- **No certifications.** No compliance or security certification is claimed (not SOC 2, ISO 27001, GDPR, HIPAA or PCI), and no penetration test was done.

More on my role and what the work shows: [docs/skills-and-role.md](docs/skills-and-role.md).

## Honest limits

The short version is in [docs/limitations.md](docs/limitations.md). The two that matter most: the LeadGate figures are from synthetic data on a single machine, and licensing terms for one of its components restrict commercial use, so none of this is an offer of a product.

## How the evidence is handled

Criteria were fixed before testing, every check has a negative control that was shown to fail, results are tied to the code that produced them, and failures are kept rather than erased. See [docs/engineering-practices.md](docs/engineering-practices.md) and [docs/provenance.md](docs/provenance.md).

## Licence and contact

Copyright © 2026 CEDR1C. All rights reserved. Reading this work and running the sample locally to evaluate it is welcome. Copying or redistributing it, commercial use, derivative works, and use as AI-training or dataset material need written permission. Nothing here is open-source licensed. See [LICENSE](LICENSE).

Contact: contact@cedr1c.app · Site: [cedr1c.app](https://cedr1c.app)
