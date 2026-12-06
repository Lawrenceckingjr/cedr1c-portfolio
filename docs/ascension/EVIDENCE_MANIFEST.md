# The Ascension: evidence manifest

Every factual claim in the documentary, with the wording the records support, its scope and its caveats. The evidence ids are the ones shown on screen. The original records are private and are not published; a reviewer can be walked through them on request. Checked against the records on 6 December 2026.

Status: **Verified** = the records support the claim as worded here. **Partial** = supported only with the stated narrowing. **Testimony** = the founder's account, with no dated record.

| Evidence id | Status | What the records support | Caveats |
|---|---|---|---|
| ASC-ORIGIN-01 | Testimony | By the founder's own account, the project began in 2024 on a 2012 Mac Mini. | No file, photo or commit from 2024 was found. The earliest dated project record is from July 2026. |
| ASC-HW-01 | Verified | One laptop workstation: a 16-core, 24-thread Intel Core i7-13700HX, 64 GB of memory, an internal NVIDIA RTX 4060 (8 GB) and an external AMD RX 7900 XTX (24 GB) on an OCuLink link. | The 16 cores are 8 performance and 8 efficiency cores. The system reports 62 GiB usable. The two GPUs have separate memory; there is no 32 GB pool. The external GPU dropped off the bus twice in November 2026. |
| ASC-BENCH-01 | Partial | In a diagnostic of 8 requests on 6 December 2026, a 27-billion-parameter open model (4-bit quantised) with speculative decoding generated 99.5 to 104.8 tokens per second on the 24 GB card (median 100.6). | A diagnostic, not a benchmark: one task type, long reasoning text that favours drafting, and 6 of the 8 runs hit the output limit without a usable answer. Other probes the same day ranged from about 72 to 110 tokens per second (median 92); an older build logged a median of 58.6. Without speculative decoding a separate test measured about 38; that is not a matched run. |
| ASC-BENCH-02 | Verified | In those same 8 requests about 85% of drafted tokens were accepted (81% to 87%). | Acceptance depends on the text. Other workloads measured 61% to 79%. |
| ASC-QUAL-01 | Verified | On a frozen set of 36 small software-maintenance tasks (12 inspect, 12 repair, 12 interrupt-and-resume), the local model working offline with an open-source agent passed 35. The miss fixed the bug but did not add the required regression test. | In-house tasks of three kinds, one run of the set. No commercial assistant was run on the same tasks; parity is not claimed. |
| ASC-CAP-01 | Verified | On 6 December 2026 the capability registry listed 40 capabilities: 11 verified protected, 23 served, 6 available to the owner only. | "Registered" does not mean independently verified. |
| ASC-CAP-02 | Verified | 11 capabilities hold a current "verified protected" status: each passed the project's own acceptance run through the locked-down service. | Internal acceptance, not an external audit. The status must be re-earned after each deployment. These 11 use no neural model. |
| ASC-HPG-01 | Partial | A composite goal-to-pipeline capability completed one protected end-to-end run that passed eight independent checks. | One run, not a standing qualification. Not shown in the film. |
| ASC-NET-01 | Verified | The locked-down worker passed 31 of 31 network-isolation checks: its outbound connection attempts were blocked and no packets left the machine. | One destination, one boot. It shows the worker cannot reach the network, not that the whole machine is offline. The narration calls these "network acceptance checks". |
| ASC-NATIVE-01 | Verified | Qualified missions completed using only the local model, with no cloud AI login or provider key available. | Small, checked missions. A cloud assistant is still the main day-to-day interface. |
| ASC-NATIVE-02 | Verified | In those qualified native missions, including the 36-task set, no external AI service was called. | Excludes hardware and electricity. It does not describe how the system was built, which used a paid cloud assistant. |
| ASC-BACKUP-01 | Verified | An encrypted backup of 17 archives was written to a second disk, verified there and test-restored; the restored files matched with zero differences. | The second disk is local, not off-site. A full bare-metal recovery has not been rehearsed. |
| ASC-LEARN-01 | Verified | The background practice loop pauses when a mission needs the model and resumes by itself: in a live case it was practising again 44.8 seconds after the mission ended. | Restart after a reboot is untested. No model weights are changed. |
| ASC-LEARN-02 | Verified | The practice school recorded 3,258 graded attempts between 4 and 6 December 2026 (2,669 passed, 565 failed, 24 interrupted). | Self-generated exercises graded by the project's own examiner. Attempts are not distinct tasks. Not an external benchmark. |
| ASC-M2-01 | Verified | On 40 in-house rule-discovery tasks, a CPU program search with no neural model solved 20, in 5 to 14 seconds each. | It also gave 9 wrong answers, and was run after the study on the same tasks. |
| ASC-M2-02 | Verified | On the same 40 tasks the model alone solved 18, the CPU search 20, and one or the other 25. The matched study did not show that the learning method speeds up learning. | The 25 is an after-the-fact count, not a deployed system. The learning result is negative; a follow-up study is running. |
| ASC-VSF-01 | Partial | On 8 November 2026 a 30-second, 60 fps clip (704×384) was assembled in 14 minutes 31 seconds on local hardware. | Single run; two new shots and one reused; the day before, the same configuration took 23.4 minutes. 60 fps is the delivery rate. See the [Dragon Forge case study](../case-studies/dragon-forge.md). |
| ASC-CHRON-07 | Verified | Recorded failures: the target video setting ran out of memory 5 of 5 times; the external GPU dropped off the bus on 14 and 22 November 2026. | No confirmed fix for the GPU drops. |
| ASC-COMP-01 | Verified | Manufacturer specifications shown in Act VI, read on 6 December 2026. Sources are in the [benchmark method](BENCHMARK_METHOD.md). | NPU TOPS is not LLM tokens per second. The RTX 5090 price is the January 2025 launch price. |
| ASC-VISION-01 | Direction | Converting compatible existing computers into local intelligence systems is the intended product direction. | Not a released product. Compatibility will not be universal. No cost or energy comparison has been made. |

## Wording changed from the script

- "At around one hundred tokens per second" became "at up to around one hundred", because the figure is the best diagnostic set, not a typical rate.
- "Network acceptance checks" is kept in the narration; on screen and here they are described as outbound-network denial checks.
- The film does not say all 40 capabilities are protected, does not claim the learning study succeeded, and does not show the two GPU memories as one pool.

A machine-readable copy is in [../../data/ascension_claims.json](../../data/ascension_claims.json).
