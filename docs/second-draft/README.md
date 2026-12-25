# CEDR1C: The Second Draft

**A follow-up to *The Ascension*.** A documentary of about five and a half minutes covering 6 to 25 December 2026, published 25 December 2026.

Four drafts from the end of a test, the local engine crashed. The saved work survived. The headline from an earlier experiment did not. This film follows the correction and the matched test that replaced it.

- Watch or download the 1080p film and the 45-second vertical cut: [release `second-draft-2026-12`](https://github.com/Lawrenceckingjr/cedr1c-portfolio/releases/tag/second-draft-2026-12)
- On the site: [cedr1c.app/#documentary](https://cedr1c.app/#documentary), first in the documentary showcase, with captions and a transcript. The two earlier films stay available beside it.
- Read: [benchmark method and all 24 paired results](METHODS.md) · [evidence manifest](EVIDENCE_MANIFEST.md) · [transcript](TRANSCRIPT.md) · [paired results as CSV](../../data/second_draft_pairs.csv)

Narration is an AI-generated voice (ElevenLabs Talia). The score and sound are original synthesis. The artwork is original CEDR1C art, animated. Diagrams marked ILLUSTRATION are not project data.

## The result, and how to read it

| Local measure | Existing prompt | With the checklist |
|---|---:|---:|
| Family-balanced mean score | 0.4775 | 0.7624 |
| Zero-score selections | 10 of 24 | 4 of 24 |
| Pair by pair | | 18 higher, 3 lower, 3 level |
| Completed generation calls | 48 | 48 |

Twenty-four paired runs on two synthetic problem families, six shared reserved inputs, 60 seconds per solver instance, one local model. This is an internal development benchmark. It does not predict a contest placement, and the effect on any official problem set or at a five-minute limit has not been measured. The design, the losses and the limits are in the [method page](METHODS.md).

## What the film says, in order

| Scene | Subject | What is claimed | Evidence |
|---|---|---|---|
| 1 | The second draft | 92 of 96 drafts were saved when the engine crashed; 23 minutes with no generation | SD-CRASH-01, SD-CRASH-02 |
| 2 | The Ascension | Where the first film ended: 35 of 36 in-house maintenance tasks | ASC-QUAL-01 |
| 3 | The workbench | One workstation, local inference; the records outlive the model | SD-BENCH-HW |
| 4 | The test | Why a schedule can break when one job moves | Illustration |
| 5 | The rule | A program that fails the public example scores zero on the rest | SD-RULE-01 |
| 6 | The missed clock | A 48-hour assessment ran about six hours late; no trigger existed | SD-E26-01 |
| 7 | The queue | A backlog that was mostly not a backlog; the first diagnosis was withdrawn | SD-QUEUE-01 |
| 8 | The verdict | 194 recovered programs: 71, 121 and 2 | SD-194-01 |
| 9 | A second deadline | RE:1GNITE submitted to Codegeist 2026 on 19 December | SD-RE1-01 |
| 10, 11 | The first headline, the correction | 21 against 4 first drafts; unequal calls, 27 against 44; recommendation withdrawn | SD-GX2-01 |
| 12, 13 | Start again, the two problems | The matched design | SD-TX-01 |
| 14 | The interruption | The crash, the exit-code defect, the manual restart | SD-CRASH-02 |
| 15 to 17 | The scorecard, where it helped, every pair | 0.4775 to 0.7624; zeros 10 to 4; 18, 3 and 3 | SD-TX-02, SD-TX-03, SD-TX-04 |
| 18 | The boundary | What the numbers cannot say | SD-TX-05 |
| 19 | The change | The checklist becomes the default; a configuration check only | SD-CUT-01 |
| 20, 21 | The next shift, research | Work that has only been opened | SD-NEXT-01, SD-NEXT-02 |
| 22 | CEDR1C | The saved work let the run continue | SD-CRASH-01 |

## Companion timeline, 6 to 25 December 2026

Each entry is labelled by what kind of thing it was. **Deployed** = running or published. **Tested** = run in isolation or in simulation. **Plan** = written, not run. **Negative** = a result that did not help, stated as such. **Correction** = an earlier statement or defect put right. Dates are UTC unless noted. "The agent" is the AI coding assistant doing the work under the founder's direction.

| When | What happened | Kind |
|---|---|---|
| 6 Dec | *The Ascension* published with its evidence manifest. | Deployed |
| 13 Dec | An independent audit of the practice coach raised six findings. All six were reproduced, corrected, tested and deployed. | Correction |
| 13 Dec | A rented-GPU pilot was planned on paper before anything was rented. The plan itself found the target was limited by the evaluator, not the GPU. | Plan, Negative |
| 14 to 15 Dec | First rented-compute runs. The first stage produced no new champions; the note on it reads "the limit was context, not compute". The overnight run was ended by the spending governor when no new qualified improvement appeared. | Deployed, Negative |
| 17 Dec | Preflight for a larger rented run found and fixed two defects, one a real race on a shared state file. | Correction |
| 18 Dec | Agent error, disclosed first: after a component was swapped, the spending governor judged a rented machine idle and destroyed it. The rule was fixed with a regression test. | Negative, Correction |
| 18 Dec | The rented fleet was torn down at its deadline and the provider read-back showed billing had stopped. Its report states that it showed no knowledge transfer, no retention gain and no independent generalization. | Deployed, Negative |
| 18 Dec | A planned 48-hour assessment ran about six hours late because no trigger existed. A recurring milestone clock was installed the same day. | Correction, Deployed |
| 18 Dec | A backlog diagnosis was corrected: 245 apparent pending items became 1, and the bottleneck claim was withdrawn. The week's report states that no case for renting more compute was supported. | Correction, Negative |
| 18 Dec | One progress report wrongly said all tests passed. The next report corrected it. | Correction |
| 19 Dec | RE:1GNITE: deployed to production, validated live on six synthetic projects, and put through an outside installation test that passed and found a real defect, which was fixed. The release was frozen and the entry was submitted to Codegeist 2026. | Deployed, Tested, External submission |
| 20 Dec | A preregistered capacity run ended with the verdict FAIL: the evidence supported no extra qualification workers beside training. | Negative |
| 20 Dec | Two rented practice launches. The first failed as a launch. The second ran three machines for 3 hours 22 minutes until a stall rule ended it; the agent recorded that it had not told the founder about that rule beforehand. | Deployed, Negative, Correction |
| 20 Dec | A later rented fleet lost its model calls. The root cause was not found. A provider read-back confirmed everything was stopped. | Negative |
| 20 Dec (US Eastern) | The 194-program recovery batch closed: 71 champions of synthetic practice families, 121 feasible and kept, 2 infeasible. Every verdict came from a fresh evaluation. No champion on the main problem set changed. | Deployed |
| 20 to 21 Dec | A four-round engineering review of the workstation. A third-party tool it inspected stayed blocked for commercial use. A guard update was shown able to fail under the old configuration before its pass was trusted. | Tested, Negative |
| 21 Dec | An independent examiner was built so stored candidates could be qualified. A read-only packaging check then found the packaged archive had lost one problem; the builder was corrected and the archive rebuilt. | Tested, Correction |
| 22 Dec | A second rented round closed without meeting any of its four targets. | Negative |
| 22 Dec | A governance audit found that no rule loaded unconditionally. An independent review reproduced two false passes in a proposed gate. | Negative |
| 23 Dec | Governance hardening passed 132 offline tests and detected 117 of 117 planted defects. At that point nothing was permanently installed. | Tested |
| 23 Dec | The practice gym was stopped and held. A replay of repair attempts recovered 14 of 27 previously failed programs. A teardown rehearsal was run against a simulated provider. | Deployed, Tested |
| 23 to 24 Dec | Results that did not help, recorded as such: a discovery pilot showed no evidence of benefit; a solver-hint pilot was not adopted (of 14 hinted drafts, 1 completed a solver run); a prompt-profile test showed no measurable effect. The agent also showed that its own screening rule would have advanced a profile with no effect 26% of the time. | Negative |
| 24 Dec | A 10-task mock qualification, labelled diagnostic only, found the main readiness problem was coverage, not selection. | Tested, Negative |
| 24 Dec | An isolated toolkit was built, tested and left switched off. A counterexample search over 67 drafts and 804 small runs found no correctness counterexample. | Tested |
| 25 Dec | The earlier checklist trial was downgraded to descriptive: unequal calls and the wrong headline measure. | Correction |
| 25 Dec | The sixth engine crash in twelve days. Recovery failed through an exit-code defect; the engine was down 23 minutes 19 seconds and was restored by hand. The fix is tested in simulation, not verified live. | Negative, Correction |
| 25 Dec | The matched paired test: 0.4775 to 0.7624 on two synthetic families. | Tested |
| 25 Dec | The checklist merged as the default. A configuration check only; its effect on official problems is not measured. Training stayed stopped. | Deployed |
| 25 Dec | A review of recovery, verification and a second inference engine was opened. | Plan |
| 25 Dec | *The Second Draft* published. | Deployed |

Checks of eligibility and registration for outside competitions were also made in this period. Their details, the contest materials and anything about sponsors are not published. A separate research project began; nothing about it is announced here.

## Where this leaves CEDR1C

Working, with evidence:

- Saved state that survives an engine crash: 92 of 96 drafts were kept and the run completed with none lost or duplicated.
- A matched way of testing a prompt change: equal calls, selection on public input only, reserved inputs fixed in advance.
- A prompt change that was adopted on that evidence and checked in all eight test prompts.
- A complete, recorded outcome for every one of 194 recovered programs.

Not yet shown, or still open:

- The effect of the checklist on any official problem set, or at a five-minute limit.
- Automatic recovery from a real engine crash. The cause of the crashes is unknown.
- Any gain from rented compute. The records say plainly that none was demonstrated.
- A result for RE:1GNITE beyond its submission.
