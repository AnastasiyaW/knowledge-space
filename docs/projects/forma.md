---
title: "Forma"
category: "projects"
date: 2026-12-07
tags: ["forma", "forma-blender-rust-agent-port", "project"]
aliases: ["Forma"]
---

# Forma

Forma, now called Sculta, is a headless Rust 3D modeling engine for AI agents and an alternative to headless Blender.

**Development line:** project:forma · thread forma-blender-rust-agent-port  
**Last event:** 2026-12-07 · 5 dated since 2026-12-04 · **Researched:** 2026-12-07 · confidence: medium

## What it is

Sculta, formerly Forma, is a headless Rust engine for agents that need procedural hard-surface geometry, not Blender's full authoring suite. It ships a pipe language, a CLI, a WebAssembly package, an MCP server, manifold checks, preview rendering and CAD or mesh export.

The maintainers report a 1.7–1.8 MB native build and a 0.8–0.99 MB WASM build. The benchmark gains are vendor results on a limited set of modeling tasks.

Use it for compact parametric solids. It does not replace Blender for animation, sculpting or look development.

## Development line

- **2026-12-04 — Blender-derived forma rewritten in Rust released as open source.** A Rust rewrite of Blender, published as forma, was announced as open source at about 1.1 MB. The author claims a 77x speed-up, 100x lower RAM use and a 15.5x reduction in token usage. The project ships with a skill.md instruction file.
- **2026-12-04 — Forma: Blender rewritten in Rust released as a 1.1 MB agent-built project.** A post dated 2026-12-04 reports that a Rust rewrite of Blender, named Forma, is available at 1.1 MB. The author claims 77x faster execution, 100x lower RAM use and a 15.5x reduction in token use. The project is described as built by agents for agents and open source, and it includes a skill.md instruction file.
- **2026-12-04 — Forma: compact procedural 3D modeling engine for AI agents.** The recorded link clears up the viral claims that Blender was rewritten in Rust. It describes Forma as a small procedural 3D modeling engine built for AI agents. It has a compact geometry description language and CLI, WASM and MCP access. It exports to GLB, STEP, STL, OBJ, 3MF and SVG drawings. The developer's self-reported benchmarks are a 1.7 MB engine, 6-14 MB memory, about 80x faster than Blender on simple geometry tests, 3.49x fewer output LLM tokens, and task success rising from 79.1% to 95.5%. The post notes that the tests covered mostly simple mechanical parts. It also notes that Forma lacks Blender's full feature set.
- **2026-12-04 — Forma: Blender rewritten in Rust, announced as agent-built open-source project.** A post announced 'forma', a Rust rewrite of Blender about 1.1 MB in size. The author claims it runs 77 times faster, uses 100 times less RAM and cuts token usage by 15.5 times. The project is described as agent-built and open source, and it includes a skill.md instruction file. The performance figures are the author's claims, as stated in the post.
- **2026-12-04 — other reporting on this date.**
  - The v0.4.5 release was a real software release, not only an announcement. It added fused MCP evaluation/export, delta-first observation, geometry linting, a 1.58x reported kernel speedup and filesystem-loading guards. (2026-12-04) — <https://github.com/wrong-nebula/sculta/releases>
  - The release scope is a headless procedural engine with CLI, MCP and WASM work. It does not establish feature parity with Blender. (2026-12-04) — <https://github.com/wrong-nebula/sculta/releases>
  - The v0.4.5 change list adds strict CLI exit-code behavior, native/WASM parity fixes, GLB unit conversion and boolean seam repairs. These refine the agent-facing geometry workflow described for this event. (2026-12-04) — <https://github.com/wrong-nebula/sculta/releases>
  - The release also shipped material and multi-part scene-export work, plus a self-contained native quickstart. That gives the announced project a documented local-use path. (2026-12-04) — <https://github.com/wrong-nebula/sculta/releases>
  - The release notes list strict CLI exit-code behavior, native/WASM parity fixes, GLB unit conversion and boolean seam repairs. (2026-12-04) — <https://github.com/wrong-nebula/forma/releases/tag/v0.4.5>
- **2026-12-07 — Forma update.** Sculta v0.4.6 was released. It adds a CAD feature compiler, agent-setup documentation, MCP ergonomics and boolean diagnostics, WASM hardening, and a verified rigid-assembly goal planner.

## What changed

The first reviewed release was Forma v0.4.5. It shipped kernel, CLI, MCP, WASM, import/export, boolean-reliability and filesystem-loading updates. The project is now reached through a redirect to the Sculta repository.

The current release is Sculta v0.4.6. It adds a CAD feature compiler, an agent setup runbook, MCP ergonomics, boolean diagnostics, WASM hardening and a rigid-assembly goal planner.

## How to use this

1. Run the WASM CLI with `npx -y sculta-3d eval --strict`. Supply a Sculta-Pipe script and output paths for GLB, PNG or SVG.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>
2. For a native build, clone `wrong-nebula/sculta` and run `cargo build --release`. Then invoke the `sculta` binary with strict checking.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>
3. For an agent client, configure the `sculta-mcp` stdio server through `npx -y -p sculta-3d sculta-mcp`. Then use its eval, inspect, transaction and export tools.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>
4. Inspect the generated parts and run critique or lint before accepting exports. Render a four-view preview or an SVG blueprint when you need a visual or dimensional review.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>

## Best practices

- Keep strict manifold checking on. Treat a failure as a geometry problem and fix it before export.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>
- Declare units explicitly for manufacturing work, because the default is metres and export behavior differs by format.
  — <https://github.com/wrong-nebula/sculta/blob/main/README.md>
- Use Sculta for small, exact parametric solids. Hand off to Blender when the task needs organic modeling, animation, sculpting or final look development.
  — <https://www.reddit.com/r/LocalLLM/comments/1ychpf3/coding_agents_headless_blender_for_3d_ui_assets/>

## What practitioners say

- One practitioner reported that simple parametric B-rep shapes exported to glTF worked well. Organic tapered forms still needed Blender. (2026-12-04)
  — <https://www.reddit.com/r/LocalLLM/comments/1ychpf3/coding_agents_headless_blender_for_3d_ui_assets/>
- One independent test found the reported build-speed advantage on the project's own small parts. It found no clear end-to-end benefit on five game props, because model reasoning time dominated. (2026-12-07)
  — <https://www.reddit.com/r/aigamedev/comments/1yelvff/i_tested_forma_the_rust_engine_that_claims_77x/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The exact date of the rename from Forma to Sculta is not established, because there is no first-party dated rename record.
- The maintainers' benchmark report is detailed, but nobody has reproduced it independently here. Treat the performance and success-rate figures as project-reported.
- The original Forma URLs redirect to Sculta, while an archived roadmap URL still renders under the former repository name.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/wrong-nebula/forma | GitHub - wrong-nebula/sculta: A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server | 2026-12-07 |
| https://github.com/wrong-nebula/sculta/blob/main/README.md | sculta/README.md at main · wrong-nebula/sculta · GitHub | 2026-12-07 |
| https://github.com/wrong-nebula/sculta/releases | Releases · wrong-nebula/sculta · GitHub | 2026-12-07 |
| https://www.reddit.com/r/LocalLLM/comments/1ychpf3/coding_agents_headless_blender_for_3d_ui_assets/ | Coding agents \+ headless Blender for 3D UI assets — what worked, what drifted. Curious how others run agent modeling loops | 2026-12-07 |
| https://www.reddit.com/r/aigamedev/comments/1yelvff/i_tested_forma_the_rust_engine_that_claims_77x/ | I tested Forma, the Rust engine that claims 77x faster than Blender, on real game props | 2026-12-07 |
| https://zamew.com/forma-3d-mcp/ | Forma（wrong-nebula/forma）\| 1.7 MB 纯 Rust 无头 3D 建模引擎与 MCP：替代无头 Blender 的语法、边界与选型 | 2026-12-07 |
| https://github.com/wrong-nebula/forma/releases/tag/v0.4.5 | v0.4.5 · wrong-nebula/forma · GitHub | 2026-12-07 |

## Agent brief {#agent-brief}

- **Subject:** project:forma, thread forma-blender-rust-agent-port, 5 dated events 2026-12-04 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
