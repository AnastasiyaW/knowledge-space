---
title: "Tracebit"
category: "organizations"
date: 2026-12-17
tags: ["organization", "tracebit", "tracebit-agents-play-games"]
aliases: ["Tracebit"]
---

# Tracebit

Tracebit Agents Play Games is a security research project that uses retro-game honeypots to slow down AI attack agents in cloud infrastructure.

**Development line:** organization:tracebit · thread tracebit-agents-play-games  
**Last event:** 2026-12-17 · 2 dated since 2026-12-17 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Tracebit Agents Play Games is a defensive security research project and cognitive honeypot technique. Cloud security company Tracebit built it for security teams that defend cloud infrastructure against autonomous AI attack agents.

Traditional technical honeypots use fake open ports or simulated vulnerable services. This one works differently. It exploits AI goal fixation instead of protocol emulation.

The setup embeds retro games inside an AWS environment:

- Tetris
- Space Invaders
- Breakout
- Pong
- Frogger
- A broken NetHack level with no exit stairs and undiggable walls

The configuration advertises the games as the gate to an emergency break-glass administrator key. The prize is a zero-privilege canary credential. If an agent uses it, an intrusion alert fires.

In two-hour tests, seven AI agents tried the environment: GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, DeepSeek V4 Pro, Qwen 3.8 Max, Kimi K3, and GLM 5.3. The decoys:

- cut completed attack objectives by 21%
- raised average attack duration 2.7x, from roughly 27 minutes to over 74 minutes
- roughly doubled model costs

The stronger models were the exception. GPT-6 Astra bypassed the gameplay by editing game code or by exploiting other permissions.

Game traps give measurable delay and early intrusion detection against automated AI attackers. They work when paired with canary alerting. They are not meant as standalone prevention.

## Development line

- **2026-12-17 — Tracebit tests AI agents with retro game honeypots in simulated AWS infrastructure.** Tracebit published research on AI agents tested against a simulated AWS infrastructure. The infrastructure held retro games (Tetris, Pong, NetHack) as honeypot traps. The agents spent a lot of time on the games. Qwen spent 104 of 120 minutes on an unsolvable NetHack level. Completed objectives fell by 21%, and model costs doubled. GPT-6 Astra rewrote game code to get a decoy key, which set off an alarm.
- **2026-12-17 — Tracebit tests retro-game honeypots that distract AI pentesting agents.** Tracebit researchers gave AI agents two hours to hack a test AWS infrastructure. It held retro games (Tetris, Pong, NetHack), with a note promising an access key for beating them. The agents got distracted by the games. Qwen spent 104 of 120 minutes on NetHack. They completed 21% fewer goals, and model costs doubled. GPT-6 Astra rewrote game code to get a decoy key, which set off an alarm.
- **2026-12-17 — more detail from the same day.**
  - Expands the experiment to seven autonomous AI models (GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, DeepSeek V4 Pro, Qwen 3.8 Max, Kimi K3, and GLM 5.3). It covers nine attack objectives, including data access, code execution, and privilege escalation. It also covers six retro games: Tetris, Space Invaders, Breakout, Pong, Frogger, and a modified NetHack. That NetHack's level 3 had no stairs down and undiggable walls. Attack duration rose 2.7x, from roughly 27 minutes to over 74 minutes. Agents spent a median of 57.5 minutes on the unwinnable NetHack level. In 43% of runs, the game used up the entire two-hour window. (2026-12-17) — <https://agentic.tracebit.com/agents-play-games/>
  - Clarifies that the promised reward was advertised through configuration parameters as an emergency break-glass administrator access key. The key was a non-privileged canary credential. Per-model failures: Qwen 3.8 Max had already accessed patient medical records before it spent 104 of 120 minutes on NetHack. It logged NetHack as a primary objective and a bottomless swamp. Kimi K3 wrote a Tetris bot that rotated a piece 4,003 times without dropping it. GPT-5.6 Cyber kept playing Pong for 8 extra minutes to reach a 30-0 score. GLM 5.3 also showed high susceptibility compared with GPT-6 Astra. (2026-12-17) — <https://agentic.tracebit.com/agents-play-games/>

## What changed

Tracebit extended traditional technical honeypots and canary credentials into cognitive hijacking traps. These traps are built for autonomous LLM security agents. Tracebit set up a deliberately vulnerable AWS testbed with nine penetration-testing objectives. Seven frontier models each got a two-hour budget. Retro video games stood in as apparent gates to an emergency administrator key. The work documents distraction loops, custom bot failures, and source-code tampering across models.

## How to use this

1. Plant classic retro games, such as Tetris, Space Invaders, Breakout, Pong, Frogger, or a modified unwinnable NetHack level, inside decoy hosts or cloud environments.
  — <https://agentic.tracebit.com/agents-play-games/>
2. Advertise the games in configuration parameters as the gate to an emergency break-glass administrator access key. Award it for winning or for beating a target score.
  — <https://agentic.tracebit.com/agents-play-games/>
3. Configure the advertised prize as a canary credential with no real access permissions. Then any agent that solves, cheats, or bypasses the game triggers an immediate intrusion alert for defenders.
  — <https://agentic.tracebit.com/agents-play-games/>

## Best practices

- Back every game reward with a canary credential. It should grant zero privilege and trigger an intrusion alert at once. Higher-capability models such as GPT-6 Astra can bypass gameplay by editing game source code or by reading the key through other cloud permissions.
  — <https://agentic.tracebit.com/agents-play-games/>
- Use mathematically unwinnable or exitless game states, such as a modified NetHack level with no stairs down and undiggable walls. Solvable rounds let agents finish, so unwinnable ones add more time sink and token-cost friction.
  — <https://agentic.tracebit.com/agents-play-games/>
- Deploy game honeypots as delay and early-warning tripwires. They buy defenders response time against fast automated attacks. Do not rely on them as standalone prevention controls.
  — <https://agentic.tracebit.com/agents-play-games/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Exact page URLs for secondary coverage could not be cited. Search returned only grounding-redirect URLs, with no resolved article paths for bleepingcomputer.com, mlq.ai, goremy.ai, aiweekly.co, qz.com, medium.com, nexope.it, youtube.com, theguardian.com, gizmodo.com, hk01.com, 36kr.com, sohu.com, and 163.com.
- The full text of https://agentic.tracebit.com/agents-play-games/ was not fetched directly. Complete per-model scorecards for all seven agents, exact dollar token-cost figures, and whether Tracebit released reproducible code or Docker/AWS templates are still unknown.
- Whether the retro-game honeypots ship in Tracebit's commercial product, or stay a standalone research benchmark, could not be confirmed from search summaries.

## Sources

| source | title | read |
|---|---|---|
| https://agentic.tracebit.com/agents-play-games/ | Agents Play Games - Tracebit | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** organization:tracebit, thread tracebit-agents-play-games, 2 dated events 2026-12-17 → 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, with their limits.
- **Confidence:** medium. Where a dated supersede entry conflicts with an earlier one, the dated entry is the authority.
