# Skills and role

**Role.** Independent AI systems and automation developer focused on building reliable, measurable software, intelligent workflows and local AI infrastructure.

**Method.** My development methodology combines AI-assisted implementation with human-directed architecture, requirements definition, acceptance criteria, engineering review and empirical verification. I use Claude Code as an engineering tool within a structured development environment designed to detect defects, enforce constraints and validate results.

## What the work here demonstrates
| Area | Evidence in this repository |
|---|---|
| AI systems architecture and local LLM deployment | LeadGate: a locally served model for classification, an independent evaluation set, agreement between labelers, a rule-based baseline. |
| Multimodal AI, AMD ROCm and NVIDIA CUDA, cross-GPU orchestration | Dragon Forge: a multi-GPU local video-generation benchmark, its resource orchestration and its quality checks. |
| Linux, Docker, PostgreSQL, REST APIs, webhooks, n8n | LeadGate: n8n in queue mode, an HTTPS gateway, Postgres, Redis, idempotent delivery, backups and restore. |
| Reliability, fault injection and failure recovery | Fault injection under load, restore drills, recovery bounds, and honest accounting of what was lost. |
| Deterministic acceptance testing | Frozen criteria, negative controls, hash-bound evidence, bounded repair cycles. |
| Performance benchmarking | Latency percentiles at declared rates, saturation behavior and run times, each with its conditions. |
| Python (standard library, typed, tested) | [samples/inference-eval](../samples/inference-eval/README.md): an HTTP model server, an evaluator with accuracy, macro-F1 and latency percentiles, and a test suite with negative controls. |
| JavaScript (browser, dependency-free) | [Scope Sheet Builder](case-studies/scope-sheet-builder.md). |
| Security-conscious development | Advisories documented with reachability evidence; secret-scanned publication. |
| MCP integrations and AI-assisted engineering | Part of the development environment the work is built in. |
| Technical writing | These documents; each states conditions and limits. |

## Scope of the evidence
The capabilities above are shown by the projects in this repository, each documented with its conditions and limits. Qualification here means engineering verification against criteria fixed in advance; it is distinct from formal regulatory or organizational certification, which is not claimed. The extent of AI-assisted implementation is stated in the Method section above and in [limitations](limitations.md).
