---
title: "Molmoweb2: molmoweb2-release — Molmoweb2 Release"
category: "projects"
date: 2026-12-02
tags: ["molmoweb2", "molmoweb2-release", "project"]
aliases: ["Molmoweb2: molmoweb2-release"]
---

# Molmoweb2: molmoweb2-release — Molmoweb2 Release

MolmoWeb2 is a family of open visual web agents for developers and researchers. It reads webpage screenshots, remembers recent actions, and emits browser actions such as click, type, scroll, and navigate.

**Development line:** project:molmoweb2 · thread molmoweb2-release  
**Last event:** 2026-12-02 · 2 dated since 2026-12-02 · **Researched:** 2026-12-03 · confidence: high

## What it is

MolmoWeb2 comes in 4B, 9B, and 27B variants based on Qwen3.5. The 27B model reaches 75.3% task success on Online-Mind2Web, though live-web results can vary.

Use it for sandboxed, monitored browser workflows. Do not use it for credentialed or payment actions.

## Development line

- **2026-12-02 — MolmoWeb2 open-source browser-use release.** As of 2026-12-02, Allen AI released MolmoWeb2. The post calls it a new best open-source browser-use tool and links to the Allen AI blog post.
- **2026-12-02 — MolmoWeb2 open-source browser-use release.** Allen AI published MolmoWeb2 on its blog and presented it as a new open-source browser-use tool.
- **2026-12-02 — other reporting on this date.**
  - The release covers three Qwen3.5-derived visual web-agent sizes: 4B, 9B, and 27B. It publishes final RL checkpoints alongside Stage 1 and Stage 2 research checkpoints. (2026-12-02) — <https://huggingface.co/allenai/molmoweb2_27B>
  - The release includes model weights, training data, a data-generation pipeline, training code, and an evaluation harness. It is not a weights-only release. (2026-12-02) — <https://allenai.org/blog/molmoweb2>

## What changed

MolmoWeb2 introduced a fully open browser-agent recipe with 4B, 9B, and 27B model weights, data, data-generation and training code, and an evaluation harness. The final checkpoints add online RL after two supervised-training stages. Stage checkpoints remain available for research and adaptation.

## How to use this

1. Choose a final RL checkpoint for agent operation. Keep Stage 1 or Stage 2 checkpoints for reproducing or adapting the training recipe.
  — <https://huggingface.co/allenai/molmoweb2_27B>
2. Serve the Qwen3.5 checkpoint through vLLM or SGLang with Qwen tool-call parsing. Then connect the endpoint to a browser harness that supplies one current screenshot per turn.
  — <https://huggingface.co/allenai/molmoweb2_27B>
3. Run the browser in a sandbox with a human who can monitor and stop it. Test the target workflow first because multi-step errors accumulate and live pages change.
  — <https://huggingface.co/allenai/molmoweb2_27B>

## Best practices

- Use the final RL checkpoint for browser tasks. Reserve intermediate checkpoints for reproducibility or customization work.
  — <https://huggingface.co/allenai/molmoweb2_27B>
- Keep the scope to browser tasks. Avoid credentials and payment details, and do not treat the model as a general coding or desktop-control agent.
  — <https://huggingface.co/allenai/molmoweb2_27B>
- Use a fixed action-space harness. Independently verify task completion instead of relying on an action sequence alone.
  — <https://allenai.org/papers/molmoweb2#page=5>

## Superseded by this

- MolmoWeb's earlier 4B and 8B Molmo-2-based release is no longer the current release line for teams seeking the newer Qwen3.5-based family and RL-trained final checkpoints.
  — <https://allenai.org/blog/molmoweb2>

## Still unknown

- No independently verified practitioner report with substantive hands-on findings was found, so community views are empty.
- The project documentation limits the released model to English and single-turn instructions. Its suitability for other languages or interactive follow-up workflows is unverified.

## Sources

| source | title | read |
|---|---|---|
| https://allenai.org/blog/molmoweb2 | Introducing MolmoWeb 2: Advancing open visual web agents with reinforcement learning | 2026-12-03 |
| https://huggingface.co/allenai/molmoweb2_27B | allenai/molmoweb2\_27B | 2026-12-03 |
| https://allenai.org/papers/molmoweb2#page=1 | MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning | 2026-12-03 |
| https://allenai.org/papers/molmoweb2#page=5 | MolmoWeb2 technical report — Model Inputs | 2026-12-03 |
| https://github.com/allenai/molmoweb/blob/main/README.md | allenai/molmoweb README | 2026-12-03 |
| https://allenai.org/blog/MolmoWeb | MolmoWeb: An open agent for automating web tasks | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:molmoweb2, thread molmoweb2-release, 2 dated events 2026-12-02 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.