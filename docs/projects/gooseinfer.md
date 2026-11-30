---
title: "Gooseinfer: gooseinfer-release-line — Gooseinfer Release Line"
category: "projects"
date: 2026-11-29
tags: ["gooseinfer", "gooseinfer-release-line", "project"]
aliases: ["Gooseinfer: gooseinfer-release-line"]
---

# Gooseinfer: gooseinfer-release-line — Gooseinfer Release Line

GooseInfer is a local LLM inference engine for practitioners running supported GGUF models on consumer hardware.

**Development line:** project:gooseinfer · thread gooseinfer-release-line  
**Last event:** 2026-11-29 · 2 dated since 2026-11-29 · **Researched:** 2026-11-30 · confidence: high

## What it is

GooseInfer runs supported GGUF models locally on consumer hardware. It provides CUDA and experimental Vulkan backends, supports several model architectures, and streams expert weights when a model is larger than GPU memory. Version v0.15.0 publishes x86-64 Linux and Windows binaries. It also records Linux CUDA checks on four models with a 32K prompt and 512 output tokens. The chosen model, OS, and backend should be validated before production use because the runtime is experimental.

## Development line

- **2026-11-29 — GooseInfer v0.15.0 released with GigaChat4 support.** GooseInfer v0.15.0, formerly a FrankenMoE project by @Endorpheen, became a local AI inference runtime under a new name. It added GigaChat4 support and universal Linux and Windows builds with CUDA and Vulkan. Reported RTX 4070 benchmarks at 32K context cover Apex, Inkling, Bonsai MTP, and GigaChat4. Linux CUDA output matching was verified for all four models. Windows CUDA and AMD Vulkan testing remain pending.
- **2026-11-29 — GooseInfer v0.15.0 released with GigaChat4 support.** GooseInfer v0.15.0, the former FrankenMoE runtime by @Endorpheen, was released under a new name with GigaChat4 support and universal Linux and Windows builds with CUDA and Vulkan. The post reports RTX 4070 benchmarks at 32K context for Apex, Inkling, Bonsai MTP, and GigaChat4. It says all four models passed a 512-token output match check on Linux with CUDA. CUDA testing on Windows and Vulkan testing on AMD remain pending.
- **2026-11-29 — other reporting on this date.**
  - The release page itself is dated 2026-11-27, not 2026-11-29. It supplies the omitted benchmark values: Apex 3408.85/79.47, Inkling 450.67/37.12, Bonsai MTP 1003.27/72.35, and GigaChat4 294.48/12.63 prefill/decode tokens per second on an RTX 4070 with a 32,768-token prompt and 512 output tokens. It also says that GigaChat4 used a 4 GiB GPU expert cache. (2026-11-27) — <https://github.com/Endorpheen/GooseInfer/releases/tag/v0.15.0>

## What changed

GooseInfer v0.15.0 publishes universal x86-64 Linux and Windows binaries with CUDA and Vulkan backends. It records Linux CUDA verification for Apex, Inkling, Bonsai MTP, and GigaChat4. The release qualifies only its Linux CUDA results. Native Windows CUDA and AMD Vulkan performance remain unqualified.

## How to use this

1. Download the release asset for the target operating system and backend. On Linux, verify it with SHA256SUMS; on Windows, use Get-FileHash.
  — <https://github.com/Endorpheen/GooseInfer/releases/tag/v0.15.0>
2. Run one supported model per GPU with the gooseinfer launcher and its model-specific subcommand. The repository documents apex, inkling, and bonsai invocation examples.
  — <https://github.com/Endorpheen/GooseInfer>
3. Use the printed loopback address for the local server. Before adopting the result, validate a real generation on the selected operating system and backend.
  — <https://github.com/Endorpheen/GooseInfer>

## Best practices

- Verify downloaded release assets before execution by following the release checksum instructions.
  — <https://github.com/Endorpheen/GooseInfer/releases/tag/v0.15.0>
- Treat the Linux CUDA results as limited to the tested artifacts and models. Independently validate native Windows CUDA and AMD Vulkan because the release does not qualify them.
  — <https://github.com/Endorpheen/GooseInfer/releases/tag/v0.15.0>
- Run one model per GPU when following the repository’s documented local-start workflow.
  — <https://github.com/Endorpheen/GooseInfer>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two reviewed event references point to the same release URL and appear to be duplicate intake records, not separate development steps.
- The public release page is dated 2026-11-27, while both reviewed event records are dated 2026-11-29.
- The repository documents older release-specific start commands. A complete v0.15.0 model-by-model invocation guide was not available through the reviewed public pages.
- No public community discussion with a dated practitioner report was found in the searched material.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Endorpheen/GooseInfer/releases/tag/v0.15.0 | GooseInfer v0.15.0 release | 2026-11-30 |
| https://github.com/Endorpheen/GooseInfer | Endorpheen/GooseInfer repository | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:gooseinfer, thread gooseinfer-release-line, 2 dated events 2026-11-29 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.