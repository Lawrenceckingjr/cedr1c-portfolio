# The Ascension: benchmark method and comparisons

## Our own measurement (ASC-BENCH-01, ASC-BENCH-02)

| Item | Value |
|---|---|
| Date | 6 December 2026 |
| Machine | Laptop workstation: Intel Core i7-13700HX, 64 GB memory; model on an external AMD RX 7900 XTX (24 GB) |
| Model | Qwen3.8-27B, 4-bit quantised (Q4_K_M class) |
| Backend | llama.cpp on the AMD GPU runtime, with a small draft model for speculative decoding (up to 4 drafted tokens per step) |
| Context | 49,152 tokens; greedy decoding |
| Workload | 8 requests: 4 rule-discovery tasks in 2 variants; short prompts (about 200 to 300 tokens), long reasoning outputs (about 2,500 to 16,000 tokens) |
| Result | 99.5 to 104.8 generated tokens per second, median 100.6 |
| Draft acceptance | 81% to 87% per request, about 85% overall |

How to read it:

- It is a diagnostic set, not a benchmark. The text was long, repetitive reasoning, which is where speculative decoding helps most. Six of the eight runs reached the output limit without a usable answer, so this measures generation speed, not usefulness.
- Other measurements the same day were lower or wider: about 72 to 110 tokens per second (median 92) and 84 to 96 in two probe sets. An older build logged a median of 58.6 over several thousand requests.
- Without the draft model, a separate test with a different tool and prompt measured about 38 tokens per second. That is the nearest baseline, not a matched run, so we do not publish a speed-up ratio.

## Third-party figures for other hardware

On one crowdsourced benchmark page ([llm-speed, Qwen3.8-27B](https://llm-speed.com/m/qwen3-8-27b), read 6 December 2026), single runs of the same model family at Q4_K_M with llama.cpp and a 4K context measured about 39, 44 and 71 tokens per second on an RTX 3090, 4090 and 5090.

These are not our measurements and not a match for ours: different context length, different workload, single runs, and the page does not state whether speculative decoding was off. The same page shows one RTX 5090 between about 66 and 75 depending on the build. **We do not claim that FORGE DEV is faster than an RTX 5090.** The supportable statement is narrower: on our own hardware, speculative decoding raised generation speed substantially on text that drafts well.

## Current AI PC specifications (ASC-COMP-01)

All read from the manufacturer on 6 December 2026.

| Product | Specification | Source |
|---|---|---|
| Copilot+ PC (definition) | NPU of 40+ TOPS; at least 16 GB DDR5/LPDDR5; at least 256 GB storage | [Microsoft Learn](https://learn.microsoft.com/windows/ai/npu-devices), [Windows 11 specifications](https://www.microsoft.com/windows/windows-11-specifications) |
| AMD Ryzen AI Max+ 395 | 16 cores, 32 threads; NPU up to 50 TOPS; up to 128 GB unified memory, of which AMD says up to 96 GB can be assigned as graphics memory; 55 W default | [AMD product page](https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-395.html), [AMD blog, 17 March 2025](https://www.amd.com/en/blogs/2025/amd-ryzen-ai-max-395-processor-breakthrough-ai-.html) |
| Intel Core Ultra 9 288V | 8 cores, 8 threads; 48 TOPS NPU; 32 GB maximum memory; 30 W base power | [Intel specifications](https://www.intel.com/content/www/us/en/products/sku/240961/intel-core-ultra-9-processor-288v-12m-cache-up-to-5-10-ghz/specifications.html) |
| NVIDIA GeForce RTX 5090 | 32 GB GDDR7; 575 W graphics power; announced January 2025 at $1,999 | [NVIDIA product page](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090.html), [NVIDIA announcement, 6 January 2025](https://nvidianews.nvidia.com/news/nvidia-blackwell-geforce-rtx-50-series-opens-new-world-of-ai-computer-graphics) |

**NPU TOPS is not LLM tokens per second.** TOPS is a vendor-stated peak rate of integer operations on the NPU. Tokens per second depends on the model, its quantisation, the backend, the context length, memory bandwidth and which device runs the model. We do not convert one into the other, and we do not rank language-model speed by TOPS.

## Where dedicated AI PCs are better

- **Power.** Rated power is far lower: 30 W and 55 W for the two laptop chips above, against 575 W for a high-end graphics card alone.
- **Portability.** They run on battery in thin machines. A laptop with an external GPU does not.
- **Unified memory.** Up to 128 GB on one chip is more model-addressable memory than any single consumer graphics card. Capacity is not speed, but it decides which models fit.
- **Support.** One warrantied machine with vendor- and OS-supported software.

## What we do and do not claim about existing machines

| Question | Position |
|---|---|
| Acquisition | The direction is to use a capable machine someone already owns. No cost comparison has been made. |
| Local inference | Demonstrated on one machine (above). Other machines are untested. |
| Memory architecture | Our two GPUs have separate memory; work is split between them and joined through host memory. |
| Offline execution | Demonstrated for small qualified missions with the worker denied network access (ASC-NET-01, ASC-NATIVE-01). |
| Engineering automation | 35 of 36 on in-house maintenance tasks (ASC-QUAL-01). No outside benchmark. |
| Knowledge persistence | A practice ledger and retained notes; no weight training (ASC-LEARN-01, -02). |
| Provider dependence | Qualified missions ran without a provider. Daily work still uses a cloud assistant. |
| Extensibility | Capabilities are added through a registry and must earn their verification (ASC-CAP-01, -02). |
| Compatibility with existing machines | Unknown beyond this machine. Not every machine will qualify. |

We do not say that a converted PC meets the Copilot+ definition, matches a dedicated AI PC on efficiency, or is cheaper or greener. None of that has been measured.
