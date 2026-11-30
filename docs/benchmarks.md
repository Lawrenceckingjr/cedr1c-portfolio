# Benchmarks and claims

Every figure in this repository is listed here with the conditions it was measured under and the caveats that go with it. The same data is in [../data/benchmarks.json](../data/benchmarks.json).

How to read this page:

- **Synthetic** means the inputs were generated for testing; no real customer data was used anywhere.
- **Measured** is a result of a recorded run. **Limitation** is a measured weakness that is stated explicitly.
- A latency figure and a throughput figure from different runs are not interchangeable. Each row says which run it comes from.
- Figures were extracted from the original run records by script, then re-derived and compared before this repository was assembled ([provenance](provenance.md)).

## LeadGate (independent project, synthetic data, one machine)

| Claim | Result | Measured under | Caveats |
|---|---|---|---|
| <a id="lg-01"></a>**LG-01** Frozen technical gates passed | **10 of 10** | criteria frozen before any remediation<br>verdict computed by a deterministic aggregator<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode<br>synthetic data | the first full pass had 5 of 10 gates failing; they were remediated and re-run (see the case study)<br>applies only inside the declared envelope; not a certification |
| <a id="lg-02"></a>**LG-02** Individual checks passed | **165 of 165** | same run as the gate verdict<br>qualification gates include negative controls demonstrated to detect deliberately introduced faults; each gate carries at least one | a count of checks is a measure of coverage effort, not of quality on its own |
| <a id="lg-03"></a>**LG-03** Sustained throughput, completed leads | **39.63 leads/s** | 10,000 unique synthetic leads, one run<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode<br>enrichment and notification were stand-in services, AI classification not in this run | saturation testing identified the system's latency trade-offs (see the saturation p99 from the same run)<br>single run, not a soak test |
| <a id="lg-04"></a>**LG-04** Acknowledgement latency p99 at saturation | **3,760 ms** | same 10,000-lead saturation run as the throughput figure<br>time until the sender receives the acknowledgement | this is the observed acknowledgement latency under saturation conditions; it is not comparable to the 10 leads/s figure |
| <a id="lg-05"></a>**LG-05** Acknowledgement latency p99 at 10 leads/s | **122 ms** | 10 leads/s for 300 seconds (3,000 unique synthetic leads)<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode<br>the declared burst ceiling of the envelope | acknowledgement latency only, not time to finish AI classification<br>stand-in enrichment and notification services |
| <a id="lg-06"></a>**LG-06** Leads failed in the 10 leads/s run | **0 of 3,000** | same 300-second run<br>every lead reconciled by the load generator against the database | none |
| <a id="lg-07"></a>**LG-07** Acknowledgement latency p99 at 2x the burst rate | **296 ms** | 20 leads/s offered (2,400 synthetic leads)<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode | lasted minutes, not hours<br>no leads were lost, but the run does not prove behaviour at higher or longer overload |
| <a id="lg-08"></a>**LG-08** AI category accuracy, held-out half | **97.5%** | 80 held-out items of a 160-item synthetic set<br>labels agreed by two independent labelers (Cohen's kappa 0.99 on category)<br>a 27B-class quantized model served locally on one GPU slot | about 2.5 in 100 category decisions were wrong on the held-out half<br>small test set; validate on your own data<br>a rule-only baseline scored far lower on the same items |
| <a id="lg-09"></a>**LG-09** AI urgency accuracy (exact), held-out half | **88.75%** | same 80 held-out items<br>urgency labeler agreement was lower (kappa 0.81) | about 1 in 9 urgency decisions were wrong<br>low-confidence results are flagged for human review, never silent |
| <a id="lg-10"></a>**LG-10** Rule-only baseline category accuracy (same items) | **41.25%** | same 80 held-out items, no model | shown so the model result has a reference point |
| <a id="lg-11"></a>**LG-11** Postgres restart, time to a processed lead | **104.7 s** | fault injected under load<br>bound for this fault: 180 s<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode | recovery time is dominated by a deliberate stuck-lead threshold plus a sweep interval |
| <a id="lg-12"></a>**LG-12** Worst recovery after a worker, webhook or Redis fault | **107.2 s** | process kill or restart under load<br>bound for these faults: 120 s<br>single Docker host (reference workstation), n8n 2.50.3 in queue mode<br>no acknowledged lead lost, duplicated or stranded in any of the four fault runs | recovery remained within the 120 s acceptance threshold, with approximately 13 s of remaining margin |
| <a id="lg-13"></a>**LG-13** Worker process kill, time to a processed lead | **105.8 s** | kill of the worker processes under load<br>bound 120 s | none |
| <a id="lg-18"></a>**LG-18** Webhook process kill, time to a processed lead | **107.2 s** | kill of the webhook processes under load<br>bound 120 s | none |
| <a id="lg-19"></a>**LG-19** Redis restart, time to a processed lead | **101.2 s** | restart of the queue service under load<br>bound 120 s | none |
| <a id="lg-14"></a>**LG-14** Full database loss, restore to a processed lead | **192.7 s** | database volume deleted and replaced by an empty cluster, then restored from the automatic backup<br>restored table identical to the pre-backup snapshot (row count and checksum)<br>bound: 600 s | leads acknowledged after the newest backup are lost on total storage loss (backup interval 15 minutes); in this test 50 such leads were lost and counted<br>the sender must re-send with the same idempotency key |
| <a id="lg-15"></a>**LG-15** Leads acknowledged after the last backup and lost on total storage loss | **50 leads** | total loss of the database volume<br>backup interval 15 minutes (default) | this exposure is by design and disclosed, not a defect |
| <a id="lg-16"></a>**LG-16** Clean install from the delivery archive | **153 s** | fresh virtual machine: 4 vCPU, 8 GB RAM, Ubuntu 24.04 minimal cloud image, Docker 29.1.3<br>second install after uninstall took less time | anonymous registry pulls are rate-limited; installation needs registry access |
| <a id="lg-17"></a>**LG-17** High-severity image advisories documented as not reachable | **8 advisories** | each documented with evidence that it is not reachable in this configuration<br>point-in-time scan of the public vulnerability database | cannot be patched in place; must be rescanned before every upgrade<br>no penetration test; no compliance certification is claimed |

## Dragon Forge (independent research project, one machine, one run)

| Claim | Result | Measured under | Caveats |
|---|---|---|---|
| <a id="df-01"></a>**DF-01** End-to-end wall time | **870.8 s** | one complete run: reused first shot intake, two freshly generated shots, voice, assembly<br>AMD RX 7900 XTX 24 GB generating, RTX 4060 laptop 8 GB for helper roles, Ubuntu 24.04<br>an LTX-2.5-family video model run locally | the first shot was reused from an earlier run, so this is not three fresh generations<br>an earlier matched run took 1,403 s; a substantial improvement was measured and its contributing factors remain under investigation |
| <a id="df-02"></a>**DF-02** Assembled clip duration | **30.05 s** | three shots of 601 frames (10.0 s) each at 60 fps | none |
| <a id="df-03"></a>**DF-03** Assembled clip frame count | **1,803 frames** | 60 fps | none |
| <a id="df-04"></a>**DF-04** Output resolution (width × height) | **704×384** | 704x384 H.264 with AAC stereo audio | modest resolution; this is a pipeline benchmark, not a delivery format |
| <a id="df-05"></a>**DF-05** Earlier matched run, wall time | **1,403 s** | same graph and settings on the previous day | the final run was about 38% faster; contributing factors remain under investigation and candidate causes have not yet been tested |
| <a id="df-06"></a>**DF-06** Freshly generated shots | **2 of 3** | two shots generated once each (no retries); the first shot was reused | reuse of the first shot is stated explicitly |
| <a id="df-07"></a>**DF-07** Out-of-memory events | **0 events** | during the final run | true sampling-peak VRAM headroom was not measured<br>device memory use of 24.5 GiB includes allocator cache and is not a headroom figure |
| <a id="df-08"></a>**DF-08** Audio level jump at the first join (raw cut) | **43.3 dB** | 100 ms RMS either side of the join<br>a known artifact of the generated audio | reduced to about +25 dB in the review mix; not fixed<br>a ghost/cross-fade of two frames follows each cut<br>cinematic quality verdict was left to the Founder |
| <a id="df-09"></a>**DF-09** Reproducible render (byte-identical to an earlier probe) | **Yes** | same graph and seed | shows determinism for this graph, not quality |

## Scope Sheet Builder (live sample)

| Claim | Result | Measured under | Caveats |
|---|---|---|---|
| <a id="sb-01"></a>**SB-01** Automated checks passing | **12 checks** | run on 2026-11-30 against the source that is live at cedr1c.app/scope-builder<br>covers rounding so payments add up to the cent, bad dates, bad prices, empty input, and the revision limit | focused browser tool: the checks cover its logic only, not accessibility audits across devices or unusual browsers<br>a deliberately broken rounding routine was shown to fail these checks when the tool was built |
