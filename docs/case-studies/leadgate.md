# LeadGate: a lead-intake service, qualified against criteria fixed in advance

LeadGate is a self-hosted lead-intake service built on n8n. In a frozen qualification suite it passed **10 of 10** technical gates and **165 of 165** individual checks, inside a declared envelope, on synthetic data, on one machine. This page explains what that does and does not mean.

*Independent research and development project, built with the human-directed, AI-assisted method described in [how this work was built](../../README.md#how-this-work-was-built).*

![LeadGate architecture](../diagrams/leadgate-architecture.svg)

## The problem

Small teams lose leads when intake is fragile: a form posts to a webhook that drops, duplicates or silently fails, a classifier is unreliable and nobody can see when, and nobody can say what happens when a component dies. I wanted to see how far a self-hosted intake service could be taken if every promise had to be backed by a test written before the result was known.

## What I built

An HTTPS gateway with per-client API keys and a body-size limit; a queue; workers that validate, de-duplicate and score each lead; optional classification by a local AI model with every fallback flagged for a human; storage in Postgres; notifications that carry a stable idempotency key and are re-sent until recorded; automatic, verified backups; a recovery sweeper for stuck leads; an operator command-line tool and runbook; and an installer that ships with its own acceptance tests.

## How it was tested

Ten gates (security, data protection, integrity, recovery, external integration, scalability, AI reliability, installation, maintainability, hand-off). The criteria and thresholds were written and hash-recorded **before** any fix was made. A deterministic aggregator, with no model involved, computed the verdict from the result files, and each result was tied to a hash of the product code so that stale results were rejected. Qualification gates include negative controls demonstrated to detect deliberately introduced faults; each of the ten gates carries at least one.

## Results

Throughput and latency are two different questions, so they are reported separately.

- **At the declared burst rate**, 10 leads/s for five minutes: acknowledgement latency p99 of **122 ms**, with **0 of 3,000** leads failed. At twice that rate for a shorter run, p99 was **296 ms**.
- **Under saturation**: **39.63 leads/s** completed over 10,000 leads, but acknowledgement p99 was **3,760 ms**. Both figures are real; they answer different questions, and the second is not comparable with the first.
- **Faults under load**: after a worker or webhook process kill, or a Redis or Postgres restart, the system returned to processing in at most **107.2 s** against a 120 s bound, with no acknowledged lead lost, duplicated or stranded.
- **Total loss of the database**: restored from the automatic backup and processing a lead again in **192.7 s**, with the restored table identical to the pre-backup snapshot.
- **AI classification**: category accuracy **97.5%** and urgency **88.75%** on the held-out half of the evaluation set, against **41.25%** for a rule-only baseline on the same items.
- **Clean install** on a fresh virtual machine in **153 s**.

All conditions and caveats for every figure are in [docs/benchmarks.md](../benchmarks.md).

## Engineering Challenges and Resolutions

The first full pass of the qualification failed half of the gates. The instructive failure was in the recovery gate. My fault injection used `docker kill` to simulate a crash. Docker treats that as an operator stop, so the container's restart policy never engaged and the recovery tests were measuring the wrong thing: they could not converge, and a "pass" there would have meant nothing. I changed the injection to kill the service processes *inside* the container, so the restart policy acts as it would in a real crash. The same cycle found two real product defects (the backup tooling was broken on the shipped image and listed no backups without saying so), which I fixed and covered with checks. The failed passes are kept, not erased, and the repair was limited to two cycles per gate.

## What this does not show

- **One machine, synthetic data.** Single Docker host, no high availability, no multi-host test, no long soak (the longest sustained run is minutes).
- **Thin recovery margin.** Component recovery took up to 107.2 s against a 120 s bound.
- **Data loss on total storage loss is bounded, not zero.** 50 leads acknowledged after the last backup were lost in the test; the sender must re-send with the same idempotency key.
- **AI is probabilistic.** About 2.5 in 100 category decisions and about 1 in 9 urgency decisions were wrong on the held-out half.
- **Security is a point-in-time statement.** 8 advisories documented as not reachable in this configuration, and they must be rescanned before any upgrade. No penetration test and no compliance certification.
- **Licensing.** n8n's Sustainable Use License limits use to a licensee's own internal business purposes, so this is not something I could sell or host for others without a commercial arrangement.
- **A gap I found while preparing this repository.** In the 2,000-lead fault run, two of the four fault commands (the process kills) exited with an error because they named stale process IDs, so that run independently evidences only the Postgres and Redis restarts. The process-kill evidence comes from the recovery gate, where the fault commands succeeded.

## Evidence

The qualification records are kept in a private repository and are not published here. Each figure above was extracted from them by script and re-checked before this repository was assembled; see [docs/provenance.md](../provenance.md). I can walk a reviewer through the frozen criteria and result files on request.
