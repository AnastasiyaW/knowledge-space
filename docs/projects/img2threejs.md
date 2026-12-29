---
title: img2threejs
category: projects
date: 2026-07-24
tags: [img2threejs, project]
aliases: ["img2threejs"]
---

# img2threejs

**Development line:** `project:img2threejs` · thread `img2threejs`  
**Last event:** 2026-07-24 · 1 dated since 2026-07-24 · **Researched:** 2026-09-05 · confidence: high

## What it is

img2threejs is an Apache-2.0 skill for Claude Code, Codex and OpenCode: from a single image it builds a TypeScript `THREE.Group` factory, not a GLB or an extracted mesh. — it breaks the object into components, materials, sockets and colliders; — it generates the model in passes and compares the render with the reference; — for characters it can build a rig and check the animation. Limitation: one image does not show hidden sides; for exact resemblance the project explicitly marks uncertain areas and asks for additional views. Verdict: suitable when readable, animatable Three.js code is needed; it does not replace photogrammetry or manual modelling for invisible geometry.

## Development line

- **2026-07-24 — img2threejs GitHub repository was publicly linked.** On 2026-07-24, the img2threejs development line included a direct link to its GitHub repository. This records a public source-reference milestone for the project; the sealed evidence does not establish its features, release status, or any specific code change.

## What changed

2026-07-15 — v1.0 released the initial object pipeline: staged sculpt, side-by-side review and runtime hierarchy; v1.1 added a mandatory inventory of small details and a strict-quality gate. 2026-07-21 — v1.2 moved humanoid characters and hybrid objects into a separate route with proportions and diagnostics. 2026-07-22 — v1.3 added the deterministic Divine Eye review harness, geometry checks and reference-grounded materials. 2026-07-24 — the project was presented as a Python tool for procedural, animation-ready reconstruction of Three.js from one reference. 2026-07-25 — v1.4.0 added a specialised CS2 weapon pipeline with provenance, geometry families and review gates. 2026-07-26 — v1.4.1 tightened the CS2 checks: component coverage, the Glock-18 contract, and evidence of real geometry instead of convincing texture. 2026-07-30 — v1.4.3 fixed 1.4.x as the accepted release line; publishing a release became possible only from an approved annotated tag. 2026-08-12 — v1.5.0 replaced the beta line: added a validatable rig, skinning, a hair pipeline, a left/right handedness check, and per-feature review gates. 2026-08-22 — v1.5.1 added a GLB-reference route: the GLB serves as a measuring tool, while the result is still TypeScript code. 2026-08-25 — v1.5.2 added measurable animation/rigging gates; missing data now means `unevaluated`, not PASS.

## How to use this

As of 2026-07-24, practitioners can use the linked GitHub repository as the project's public source reference, while verifying its current functionality and version status directly before relying on it.

1. Clone the repository into the skills directory; the core needs Python 3.10+ and the standard library.
  — <https://github.com/img2threejs/img2threejs>
2. Give the agent an image and call `/img2threejs`; the pipeline classifies the subject itself and creates the assessment/spec.
  — <https://github.com/img2threejs/img2threejs>
3. Run strict-quality validation and generate the TypeScript factory only after the gate is passed.
  — <https://github.com/img2threejs/img2threejs>
4. For long work and a character, create a state index, then resume the next permitted pass via `forge/next.py`.
  — <https://github.com/img2threejs/img2threejs>
5. If there is a GLB of the character, use the separate GLB-reference route; without it, stay on the image-driven core pipeline.
  — <https://github.com/img2threejs/img2threejs/releases/tag/v1.5.1>

## Best practices

- Start with an isolated hard-surface object with a readable silhouette; do not present hidden surfaces as measured.
  — <https://github.com/img2threejs/img2threejs>
- First list the identity-defining details and bind each one to a component or material; do not bypass `--strict-quality`.
  — <https://github.com/img2threejs/img2threejs>
- Check each pass with one comparison sheet "reference next to render", and do not move on without PASS.
  — <https://github.com/img2threejs/img2threejs>
- For characters, do not treat an existing `AnimationClip` as working animation: run the rig/animation gates and treat `unevaluated` as an unfinished check.
  — <https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md>

## Superseded by this

- 2026-07-30: automatic publishing after a PR merge is obsolete; a release requires an approved annotated version tag.
- 2026-08-12: `1.4.4-beta.1`, `1.4.4-beta.2` and `v1.5-beta` were replaced by the stable v1.5.0; 1.4.4 was not published as stable.
- 2026-08-25: the rule "a clip without travel/rise can be repeated" was replaced by measuring pose return and pelvis position; an unverified loop must no longer be implicitly treated as `false`.

## Still unknown

- The repository the original link pointed to currently redirects from `hoainho/img2threejs` to `img2threejs/img2threejs`; the date and reason for the move are not established.
- The current changelog contains an Unreleased section after v1.5.2; it is not a published release and should not be considered an available stable version.
- 2026-07-24 — On the same date an independent catalogue clarifies the practical frame: this is a Python tool that builds a procedural, animation-ready Three.js model from a reference; it is not a separate mesh/image-to-3D service ([source](https://buttondown.com/surfaced/archive/surfaced-friday-july-24-2026/)).
- 2026-07-15 — v1.0 and v1.1: staged object pipeline and mandatory inventory of small details with a strict-quality gate ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-07-21 — v1.2: separate route for humanoid characters and hybrid subjects ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-07-22 — v1.3: Divine Eye and deterministic checks of geometry, materials and inputs ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-07-25 — v1.4.0: CS2 weapon pipeline with provenance and family-specific reconstruction ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-07-26 — v1.4.1: component-coverage gate and Glock-18 contract ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-07-30 — v1.4.3: accepted 1.4.x release line and release only from an approved annotated tag ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-08-12 — v1.5.0: validatable rig, skinning, hair subsystem and review gates for characters ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).
- 2026-08-22 — v1.5.1: GLB-reference route with parameter measurement and a code result ([source](https://github.com/img2threejs/img2threejs/releases/tag/v1.5.1)).
- 2026-08-25 — v1.5.2: executable animation/rigging gates, where unverified input cannot become PASS ([source](https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md)).

## Sources

| source | title | read |
|---|---|---|
| https://github.com/hoainho/img2threejs | img2threejs repository redirect to canonical organization repository | 2026-09-05 |
| https://github.com/img2threejs/img2threejs | img2threejs README | 2026-09-05 |
| https://github.com/img2threejs/img2threejs/blob/main/CHANGELOG.md | img2threejs changelog | 2026-09-05 |
| https://github.com/img2threejs/img2threejs/releases/tag/v1.5.1 | Release 1.5.1: add the GLB-reference route | 2026-09-05 |
| https://buttondown.com/surfaced/archive/surfaced-friday-july-24-2026/ | Surfaced — Friday, July 24, 2026 | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:img2threejs`, thread `img2threejs`, 1 dated events 2026-07-24 → 2026-07-24.
- **Practical note:** As of 2026-07-24, practitioners can use the linked GitHub repository as the project's public source reference, while verifying its current functionality and version status directly before relying on it.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
