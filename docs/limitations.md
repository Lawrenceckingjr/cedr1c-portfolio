# Limitations

Technical operating boundaries, benchmark conditions and deployment considerations.

## Applies to everything here
- **Independent R&D projects.** LeadGate and Dragon Forge are independent research and development systems and have not been deployed for third parties. The live items are the static CEDR1C site and the Scope Sheet Builder on it.
- **AI-assisted implementation.** Code and documentation were largely produced by an AI coding assistant under my architecture, acceptance criteria, review and testing.
- **One machine, one run.** Results come from a single reference workstation. Nothing was tested on other hardware, and minimum hardware requirements are **not** established.
- **Qualification, not certification.** The results are engineering qualification against criteria fixed in advance. They are not formal regulatory or organizational certifications (SOC 2, ISO 27001, GDPR, HIPAA, PCI), and no external penetration test was performed.

## LeadGate
- Synthetic data only; stand-in enrichment and notification services in the capacity runs.
- Single host: no high availability, no multi-host scaling, no long soak test.
- Recovery after a component fault took up to 107.2 s against a 120 s acceptance bound, which leaves approximately 13 s of margin.
- Total storage loss loses leads acknowledged after the last backup (50 leads in the test); the sender must re-send with the same idempotency key.
- AI classification is probabilistic; about 2.5 in 100 category and about 1 in 9 urgency decisions were wrong on the held-out half of a small set.
- 8 advisories documented as not reachable in this configuration; a point-in-time scan that must be repeated before any upgrade.
- n8n's Sustainable Use License limits use to a licensee's own internal business purposes, and Redis 7.4 carries source-available terms; neither is redistributed here, and neither would let me resell or host this for others without a commercial arrangement.
- In the 2,000-lead fault run, two of four fault commands exited with an error (stale process IDs), so that run evidences only the Postgres and Redis restarts; process-kill evidence comes from the recovery gate.

## Dragon Forge
- One run, and the first shot was reused, so the timing covers two fresh generations.
- A substantial speed-up against an earlier matched run was measured; its contributing factors remain under investigation.
- True peak memory headroom was not measured.
- Known artifacts: a loud audio jump at the joins, a two-frame ghost after each cut, softer fresh shots, and a character detail that should not be there. This evaluation focused on pipeline performance rather than final cinematic quality.
- The model and its community components are third-party; their licence terms have not been verified for commercial use, and no weights are included.

## Scope Sheet Builder
- A focused browser tool; the checks cover its logic only.

## This repository
- All rights reserved: viewing and evaluating only, no redistribution or reuse without permission (see [LICENSE](../LICENSE)).
- No sanitized resume is included because no approved copy was available.
- Approved promotional footage and comparison media are published on the website ([documentary](https://cedr1c.app/#documentary), [media evidence](https://cedr1c.app/#media-evidence)). Private original production assets, proprietary workflows and source material are not included here.
