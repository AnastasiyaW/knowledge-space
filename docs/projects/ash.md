---
title: "Ash"
category: "projects"
date: 2026-12-04
tags: ["ash", "ash-physical-ai-edge-model", "project"]
aliases: ["ASH", "Ash"]
---

# Ash

Ash is a pair of compact vision-language-action checkpoints for DROID/Franka robots and LIBERO simulation.

**Development line:** project:ash · thread ash-physical-ai-edge-model  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-08 · confidence: medium

## What it is

Ash-Droid takes two camera images, robot state and a text instruction, and returns robot actions. Ash-Libero targets the LIBERO simulated Franka setup.

The released checkpoints have 1.51B and 1.46B parameters, against 3.62B for their pi0.5 bases.

Use it as a starting point for fine-tuning and evaluation, not as an unsupervised robot-control system.

## Development line

- **2026-12-04 — Ash: compact physical AI model for the edge released.** Multiverse Computing CAI published a blog post on Hugging Face introducing Ash, which it describes as a leading physical AI model built for edge deployment.
  - The release has two parts: Ash-Droid, a 1.51B-parameter generalist derived from pi05\_droid\_jointpos, and Ash-Libero, a 1.46B-parameter LIBERO specialist derived from pi05\_libero. The model card says access to the repository is gated and the license terms are specific to the model, so this is not an Apache-2.0 release. (2026-12-04) — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>

## What changed

Ash now offers two compressed pi0.5-derived checkpoints under gated, model-specific license terms. Ash-Droid is for the DROID Franka setup. Ash-Libero is for the LIBERO simulated setup.

## How to use this

1. Accept the repository conditions. Choose Ash-Droid for the DROID Franka setup or Ash-Libero for LIBERO simulation. Other robot embodiments need fine-tuning.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>
2. For Ash-Droid, install the documented openpi revision or the LeRobot environment and download the checkpoint. Then start the provided policy server or load AshPolicy.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>
3. At each control decision, give the policy the required camera observations, the robot state and a text instruction. Pass the returned action chunk through a robot controller with physical safeguards.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>
4. Reset the policy at the start of each episode. Validate behaviour on the target robot and tasks before deployment.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>

## Best practices

- Use the documented 10 denoising steps. Ash was trained and evaluated with that setting.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>
- Put the action policy behind speed and force limits, an emergency stop and human supervision. Validate behaviour on the target hardware independently before deployment.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>
- Read the reported success rates as simulation results from the developer's own runs. They guarantee neither safety nor performance on a physical robot.
  — <https://huggingface.co/MultiverseComputingCAI/Ash-DROID>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent physical-robot evaluation or practitioner report was found.
- The model-card benchmark figures come from the developer's own runs. The final checkpoint and training settings were chosen using benchmark evaluations, not a separate held-out benchmark.
- Ash-Droid and Ash-Libero have different embodiments and action interfaces. Do not assume performance or integration guidance for one applies to the other.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model | Ash: a leading Physical AI model built for the edge | 2026-12-08 |
| https://huggingface.co/MultiverseComputingCAI/Ash-DROID | MultiverseComputingCAI/Ash-DROID · Hugging Face | 2026-12-08 |
| https://www.openrobotics.dev/zh/models | 机器人基础模型 API：VLA、世界模型 · OpenRobotics | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:ash, thread ash-physical-ai-edge-model, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
