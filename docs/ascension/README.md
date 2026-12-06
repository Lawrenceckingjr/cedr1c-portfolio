# CEDR1C: The Ascension

**Engineering Against the Odds.** A three-minute documentary, published 6 December 2026.

- Watch or download the 1080p film: [release `ascension-2026-12`](https://github.com/Lawrenceckingjr/cedr1c-portfolio/releases/tag/ascension-2026-12)
- On the site: [cedr1c.app/#documentary](https://cedr1c.app/#documentary), in the documentary showcase beside the first film, *Engineering Against the Odds* (November 2026)

Every figure in the film carries an on-screen evidence id. Each id is listed, with its exact scope and its caveats, in the [evidence manifest](EVIDENCE_MANIFEST.md). How the numbers were measured, and how the comparisons with other hardware are limited, is in the [benchmark method](BENCHMARK_METHOD.md).

## What the film says, in order

| Act | Subject | What is claimed | Evidence |
|---|---|---|---|
| I | The underdog | The founder's account of starting in 2024 on a 2012 Mac Mini | ASC-ORIGIN-01 (testimony, no dated record) |
| II | The forge | One machine became an engineering environment: Linux, automation, local AI, a machine inventory | ASC-CHRON-02 to -09, ASC-VSF-01 |
| III | Built different | FORGE DEV: one laptop, two GPUs with separate memory, a 27-billion-parameter local model | ASC-HW-01, ASC-BENCH-01, ASC-BENCH-02 |
| IV | Receipts | 40 registered capabilities, 35 of 36 native qualification tasks, 31 of 31 network-isolation checks, missions without a cloud provider | ASC-CAP-01, ASC-CAP-02, ASC-QUAL-01, ASC-NET-01, ASC-NATIVE-01, ASC-NATIVE-02, ASC-BACKUP-01 |
| V | The machine goes to school | A practice loop that records passes and failures, including a study that did not show a gain | ASC-LEARN-01, ASC-LEARN-02, ASC-M2-01, ASC-M2-02 |
| VI | Break the meta | Manufacturer specifications of current AI PCs, and a future direction | ASC-COMP-01, ASC-VISION-01 |
| VII, VIII | The warning, the movement | Statements of intent, not measurements | none needed |

## Engineering chronology

| When | Milestone | Note |
|---|---|---|
| 2024 | First work on a 2012 Mac Mini | The founder's account. No dated record from that period survives. |
| July 2026 | Earliest dated project record: a repository baseline on a Windows laptop with one NVIDIA GPU; first local image-generation test | |
| 30 September 2026 | Move to Linux (Ubuntu) | |
| October 2026 | An external AMD RX 7900 XTX joins the laptop; first heavy use is a 100-test local-model evaluation | |
| 1 November 2026 | Dual-GPU test: the NVIDIA and AMD cards each in their own process, data passed through host memory | The cards do not share memory. |
| 8 November 2026 | Dragon Forge: a 30-second, 60 fps clip assembled in 14 min 31 s | Single run; one of three shots reused. |
| 14 and 22 November 2026 | The external GPU drops off the bus twice | Cause unresolved. |
| 16 November 2026 | Machine inventory (a registry and a query service for the machine's own facts) | |
| 2 to 4 December 2026 | CEDR1C workspace: a governed capability registry and a practice school | |
| 5 December 2026 | Protected acceptance passes; operating baseline frozen (39 capabilities, 11 verified protected) | |
| 6 December 2026 | ASCENSION: 35 of 36 native qualification, 40 capabilities, 31 of 31 network checks, automatic practice running, encrypted backup verified | A learning-acceleration study returned a negative result. |

## Where CEDR1C stands today

Working, with evidence:

- A local 27-billion-parameter model serves engineering missions on one laptop workstation with an external GPU.
- On a frozen set of 36 small maintenance tasks the local model, working offline with an open-source agent, passed 35.
- 11 of 40 registered capabilities hold a current protected verification. The protected worker is denied outbound network access (31 of 31 checks).
- A background practice loop runs by itself and yields to missions.
- Encrypted backups were written to a second disk and test-restored with zero differing files.

Not yet shown, or still open:

- No comparison with a commercial assistant has been run, and no parity is claimed. A cloud assistant is still the main day-to-day interface.
- The qualification tasks are small and written in-house. Harder, longer and unfamiliar work is not yet qualified.
- The learning-acceleration study did not show a gain. A follow-up study is running. No model weights are trained.
- A composite goal-to-pipeline capability has one protected run with eight checks, not a standing qualification.
- Restart of the practice loop after a reboot, and a full bare-metal recovery, have not been rehearsed.
- The external GPU link has failed twice without a confirmed fix.

## Direction: the computer you already own

Manufacturers are selling a new generation of AI PCs. Many people bought a capable gaming rig, workstation or laptop before that transition. The direction for CEDR1C is to turn a compatible machine of that kind into a local intelligence system: engineering instead of replacement.

This is a statement of direction. There is no released conversion product, compatibility will not be universal, and no cost or energy comparison with a new AI PC has been made. Dedicated AI PCs have real advantages in power draw, portability, vendor support and, on some chips, unified memory; the [benchmark method](BENCHMARK_METHOD.md) lists them with sources.

## Production notes

- Narration: an AI-generated voice (ElevenLabs Talia), the same voice as the first documentary.
- Artwork: original CEDR1C artwork, AI-assisted, animated with a deterministic compositing renderer (layered parallax, particles, kinetic type). No neural video generation was used for this film.
- Real material: a GPU monitor capture from 1 November 2026 and one frame of AI-generated Dragon Forge footage. The small computer in Act I is an illustration.
- Score and effects: original synthesis. Typefaces: Anton and Rajdhani (SIL Open Font License), DejaVu Sans Mono.
- The film is 3 minutes long, 1920×1080 at 60 frames per second, with captions.

## Support

CEDR1C is independent work. To support it, see [cedr1c.app/#support](https://cedr1c.app/#support). To discuss a project, write to contact@cedr1c.app.
