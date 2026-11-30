# Dragon Forge: a 30-second, 60 fps clip generated locally on a consumer GPU

Dragon Forge is a benchmark of a local text-and-image-to-video pipeline: can one workstation, with a consumer AMD GPU doing the generation and a second GPU handling helper roles, produce a multi-shot clip without a hosted service? In the final run it assembled a **30.05 s** clip of **1,803 frames** at 60 fps, **704×384**, in **870.8 s** wall time, with **0** out-of-memory events.

*Independent research and development project, built with the human-directed, AI-assisted method described in [how this work was built](../../README.md#how-this-work-was-built); the report was also reviewed by a separate, independent agent run.*

![Dragon Forge pipeline](../diagrams/dragon-forge-pipeline.svg)

## The problem

Hosted video models are easy to rent and hard to verify. I wanted to know what a single local machine can really do, with numbers that cannot be flattered by retries: the benchmark was allowed exactly **one** live run, so a lucky second attempt could not be hidden.

## What I built

A pipeline that plans three shots, generates two of them on the main GPU while a second GPU runs the helper roles, assembles them into one 60 fps clip with voice, and runs automatic checks on the result (black frames, frozen frames, silences, loudness and the audio level around each join). The generation model is an LTX-2.5-family video model run locally; its weights are third-party and are not included here.

## Results

- **End to end:** **870.8 s**. An earlier matched run of the same graph took **1,403 s**. A substantial performance improvement was measured; contributing factors remain under investigation, and candidate causes have not yet been tested.
- **Output:** **30.05 s**, **1,803 frames**, **704×384**.
- **Fresh versus reused:** only **2 of 3** shots were generated in the run; the first shot was reused from an earlier run and its intake was part of the timing. This is disclosed on purpose.
- **Memory:** **0 events** out-of-memory events. I did **not** measure true peak memory headroom, and the device-level figure in the logs includes allocator cache, so it is not a headroom number.
- **Determinism:** the freshly generated middle shot was byte-identical to an earlier probe of the same graph and seed (**Yes**).

Every condition and caveat is in [docs/benchmarks.md](../benchmarks.md).

## What went wrong, and what I did about it

The first attempt at the final run was refused by the pipeline's own GPU-fault safety check, and it was refused for two reasons at once. The previous boot really had a GPU fault (a ring timeout followed by a device-lost reset), which is a good reason to hold GPU work. Separately, the safety check had a bug: it passed a boot identifier to the system log tool in a form that tool rejects, so it failed closed on every request. Nothing was generated, nothing was retried, and the refusal is preserved unchanged. I fixed the parsing bug with tests, had the fix and the plan independently reviewed, cleared the safety hold only after that review and my explicit approval (the current boot had no GPU faults), and then ran the benchmark once.

## Open items

- **Audio at the joins.** The raw cut has a loud jump in level at each join (**43.3 dB** at the first), reduced but not removed in the review mix.
- **Cut artifacts.** A two-frame ghost or cross-fade follows each cut.
- **Quality of the fresh shots.** They are softer than the reused one, and a character detail that should not be there (a glowing temple implant) appears in them.
- **Scope of evaluation.** This evaluation focused on pipeline performance rather than final cinematic quality.
- **Resolution.** 704×384 is modest. This is a pipeline benchmark, not a delivery format.

## Media

Approved promotional footage and comparison media are public: the [documentary, "Engineering Against the Odds"](https://cedr1c.app/#documentary) and the [before-and-after media evidence](https://cedr1c.app/#media-evidence). Private original production assets, proprietary workflows and source material are not published. The generation model and its community components carry their own licence terms, which I have not verified for commercial use.

## Evidence

The run record and reviews are kept privately; figures here were extracted from them by script (see [docs/provenance.md](../provenance.md)).
