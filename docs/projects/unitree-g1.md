---
title: "Unitree GD01"
category: "projects"
date: 2026-12-10
tags: ["project", "unitree-g1", "unitree-gd01", "unitree-gd01-development"]
aliases: ["Unitree GD01"]
---

# Unitree GD01

Unitree GD01 is a manned mecha listed at $650,000; the G1 five-ball juggling work filed here is a browser simulation.

**Development line:** project:unitree-g1 · thread unitree-gd01-development  
**Last event:** 2026-12-10 · 2 dated since 2026-05-12 · **Researched:** 2026-12-11 · confidence: medium

## What it is

The Unitree G1 five-ball juggler is an open-source MuJoCo WebAssembly simulation for people studying visual whole-body manipulation. It combines stereo vision, proprioception, reinforcement learning and a controller that runs in the browser. Public evidence covers simulation only, not a physical G1. Use it as simulation work you can inspect, not as proof of hardware performance.

## Development line

- **2026-05-12 — iXBT News reported on the Unitree GD01.** On 2026-05-12, iXBT News published an item about the Unitree GD01. Its URL contains the figure 650, but the available evidence does not say what that figure stands for. Treat this as a provisional event until the source is reviewed.
- **2026-12-10 — Unitree G1 robot trained to juggle five balls in simulation.** A post reports that a developer is teaching a Unitree G1 humanoid robot to juggle five balls. So far the juggling runs only in simulation, and a cannon fires heavy balls at the robot as an added challenge.
  - The project is a browser-based MuJoCo experiment, not a physical robot demonstration. Public reporting describes a teacher with privileged simulated state and a student using simulated stereo vision plus body sensors. Physics runs at 500 Hz, control at 50 Hz, and medicine-ball disturbances are configurable up to 4 kg. (2026-12-06) — <https://robotsbeat.com/unitree-g1-five-ball-juggling-stereo-vision-simulation/>
  - Unitree describes GD01 as a production-ready manned mecha with a listed price of $650,000, not as a Unitree G1 juggling simulation. (undated) — <https://www.unitree-robot.com/GD01/>
  - Unitree lists GD01 under industrial robots and G1 separately under humanoid robots. (undated) — <https://www.unitree-robot.com/GD01/>

## What changed

The project publishes its simulation code, browser demo and teacher-to-student controller for a five-ball cascade. Public material shows no sim-to-real evaluation.

## How to use this

1. Clone the public repository and install its Python package. This lets you inspect or retrain the teacher and student policies.
  — <https://github.com/schani/robot-juggler>
2. Serve the repository's web directory with a local static HTTP server. Open it in a modern browser to run the simulation.
  — <https://github.com/schani/robot-juggler>
3. Use the browser controls to pause or reset the simulation. They also launch disturbances from the four directions or the camera direction.
  — <https://hostr.flingit.run/s/robot-juggler/>

## Best practices

- Keep privileged ball state in the training-only teacher. Evaluate the deployed student from stereo vision and noisy proprioception, not simulator ground truth.
  — <https://github.com/schani/robot-juggler>
- Treat medicine-ball results as simulated perturbation tests. Do not infer physical-robot impact tolerance from them.
  — <https://robotsbeat.com/unitree-g1-five-ball-juggling-stereo-vision-simulation/>

## What practitioners say

- One juggling-community commenter found the simulated cascade too hurried. They suggested longer hand dwell time and a narrower standing stance. (2026-12-08)
  — <https://www.reddit.com/r/juggling/comments/1yflpe1/robot_that_juggles_in_your_browser/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No public physical-G1 trial, transfer protocol, repeatability metric or safety validation was found.
- The repository has no independently reviewed benchmark for juggling success or disturbance tolerance.
- The public material does not settle the provenance or licensing of every included robot asset and trained policy artifact.

## Sources

| source | title | read |
|---|---|---|
| https://x.com/markprobst/status/2129685280609460605 | Unitree G1 robot trained to juggle five balls in simulation | 2026-12-11 |
| https://github.com/schani/robot-juggler | GitHub - schani/robot-juggler: Standing Unitree G1 humanoid juggling 5 balls via strictly onboard stereo vision — running 100% client-side in MuJoCo WASM. | 2026-12-11 |
| https://hostr.flingit.run/s/robot-juggler/ | Unitree G1 · 5-Ball Stereo Juggling | 2026-12-11 |
| https://robotsbeat.com/unitree-g1-five-ball-juggling-stereo-vision-simulation/ | Simulated Unitree G1 Learns to Juggle Five Balls | 2026-12-11 |
| https://www.reddit.com/r/juggling/comments/1yflpe1/robot_that_juggles_in_your_browser/ | Robot that juggles in your browser : r/juggling | 2026-12-11 |
| https://www.unitree-robot.com/GD01/ | Unitree GD01 | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:unitree-g1, thread unitree-gd01-development, 2 dated events 2026-05-12 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
