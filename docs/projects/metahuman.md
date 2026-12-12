---
title: MetaHuman
category: projects
date: 2022-06-10
tags: [metahuman, metahuman-development-and-applications, metahuman_applications, project]
aliases: ["MetaHuman"]
---

# MetaHuman

**Development line:** `project:metahuman` · thread `metahuman-development-and-applications`  
**Last event:** 2022-06-10 · 1 dated since 2022-06-10 · **Researched:** 2026-09-04 · confidence: high

## What it is

MetaHuman is an Unreal Engine framework for character artists, virtual-production teams, and game developers.

- Asset creation: builds editable face, body, hair, clothing, and material assets.
- Mesh conforming: fits scans, sculpts, and other meshes to an animation-ready MetaHuman.
- Target assembly: packages assets for cinematic or real-time targets.

## Development line

- **2022-06-10 — MetaHuman update introduced custom-head import.** We track landmarks on a textured custom facial mesh and cloud-match it to MetaHuman topology. The system returns a fully rigged character. The release added 23 grooms, ten facial animation loops, six body poses, five facial poses, and UE5 rigging and retargeting compatibility.

## What changed

- **2022-06-10** — Mesh to MetaHuman launched in the Unreal Engine MetaHuman Plugin. We track landmarks on a textured custom facial mesh and cloud-match it to MetaHuman topology. It returns a fully rigged character. The release added 23 grooms, ten facial animation loops, six body poses, five facial poses, and UE5 rigging and retargeting compatibility.
- **2022-06-21** — The linked video cannot currently be retrieved or identified reliably, so no release claim is attached to this date.
- **2023-06-15** — MetaHuman Animator added high-fidelity facial-performance solving from iPhone or stereo head-mounted-camera capture.
- **2024-03-28** — MetaHuman became available in UEFN. Unreal Engine 5.4 introduced the CLO/Marvelous Designer path for dynamic clothing.
- **2025-06-03** — MetaHuman 5.6 left Early Access and moved Creator, Animator, and Mesh to MetaHuman into Unreal Engine. It added parametric bodies, Outfit Assets, real-time animation from supported cameras or audio, and broader licensing.
- **2026-06-17** — MetaHuman 5.8 added full-body Mesh to MetaHuman, MetaHuman Crowds, and further open-sourced technology components.

## How to use this

From 2022-06-10, we can evaluate MetaHuman's custom-head import workflow for digital humans instead of treating it as limited to default character presets.

1. Install Unreal Engine with MetaHuman Creator Core Data, then enable the MetaHuman Creator plugin in the project.
  — <https://dev.epicgames.com/documentation/metahuman/getting-started-with-metahuman-creator-in-unreal-engine>
2. Create a MetaHuman Character asset in the Content Browser, edit its face, body, and materials, then assemble it for the intended Unreal target.
  — <https://dev.epicgames.com/documentation/metahuman/metahuman-creator-in-unreal-engine>
3. For a scan or sculpt, import the mesh and create a MetaHuman Identity. Track a neutral pose, run Identity Solve, then auto-rig or conform the result in the in-engine Creator workflow.
  — <https://dev.epicgames.com/documentation/metahuman/from-mesh>
4. If moving an older web-created character forward, use Quixel Bridge’s Migrate or Import and Migrate path rather than continuing to edit it as a legacy web asset.
  — <https://dev.epicgames.com/documentation/metahuman/metahuman-creator-migration-guide-in-unreal-engine>

## Best practices

- Use a textured FBX or OBJ with visible sclera. Choose OBJ for meshes above 200,000 vertices because FBX import can be much slower.
  — <https://dev.epicgames.com/documentation/metahuman/from-mesh>
- Use a frontal neutral pose with clear facial features. Add side frames only to correct poorly fitted ears or nostrils.
  — <https://dev.epicgames.com/documentation/metahuman/from-mesh>
- For restricted networks, allowlist Epic’s texture-synthesis, auto-rigging, and required S3 endpoints before building a production workflow.
  — <https://dev.epicgames.com/documentation/metahuman/getting-started-with-metahuman-creator-in-unreal-engine>

## Superseded by this

- 2022-06-09 — MetaHuman Creator’s Early Access web-app-centered workflow is obsolete for new UE 5.6+ projects. Creator is integrated into Unreal Engine.
- 2025-06-03 — Mesh to MetaHuman no longer creates a new character in the MetaHuman Creator web application. Create the identity and conform it in Unreal Engine instead.

## Still unknown

- The 2022-06-21 YouTube URL could not be fetched or resolved to a title, author, or publication date. Its relationship to the MetaHuman product-development timeline is therefore unverified.

## Sources

| source | title | read |
|---|---|---|
| https://www.fxguide.com/fxfeatured/huge-update-for-metahuman-import-your-own-head/ | Huge update for MetaHuman: import your own head! | 2026-09-05 |
| https://www.metahuman.com/news/new-release-brings-mesh-to-metahuman-to-unreal-engine-and-much-more | New release brings Mesh to MetaHuman to Unreal Engine, and much more! | 2026-09-05 |
| https://www.metahuman.com/news/delivering-high-quality-facial-animation-in-minutes-metahuman-animator-is-now-available?lang=en-US | Delivering high-quality facial animation in minutes, MetaHuman Animator is now available! | 2026-09-05 |
| https://www.metahuman.com/news/metahuman-comes-to-uefn-dynamic-clothing-with-marvelous-designer-and-more | MetaHuman comes to UEFN, dynamic clothing with Marvelous Designer and more | 2026-09-05 |
| https://www.metahuman.com/news/metahuman-leaves-early-access-with-a-feature-packed-new-release | MetaHuman leaves Early Access with a feature-packed new release | 2026-09-05 |
| https://forums.unrealengine.com/t/metahuman-5-8-released/2729288 | MetaHuman 5.8 Released! | 2026-09-05 |
| https://dev.epicgames.com/documentation/metahuman/getting-started-with-metahuman-creator-in-unreal-engine | Getting Started with MetaHuman Creator in Unreal Engine | 2026-09-05 |
| https://dev.epicgames.com/documentation/metahuman/metahuman-creator-in-unreal-engine | MetaHuman Creator in Unreal Engine | 2026-09-05 |
| https://dev.epicgames.com/documentation/metahuman/from-mesh | From Mesh | 2026-09-05 |
| https://dev.epicgames.com/documentation/metahuman/metahuman-creator-migration-guide-in-unreal-engine | MetaHuman Creator Migration Guide in Unreal Engine | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:metahuman`, thread `metahuman-development-and-applications`, 1 dated events 2022-06-10 → 2022-06-10.
- **Practical note:** From 2022-06-10, we can evaluate MetaHuman's custom-head import workflow when planning digital-human creation, rather than treating it as limited to its default character presets.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:2bd66fd0cf834e0a95afe46a89e881047249e4f3138a704352dbe962264cdab4 -->
## 2022-06-10 — MetaHuman adds Mesh to MetaHuman for custom facial meshes

MetaHuman added an Unreal Engine plugin workflow. It fits MetaHuman topology to a scanned, sculpted, or modeled facial mesh and produces a rigged character for further editing.

### Usage and practices

- Install Unreal Engine with MetaHuman Creator Core Data, create a project, and enable the MetaHuman Creator plugin. [Source](https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator)
- Create a MetaHuman Character asset in the Content Browser. Open it in MetaHuman Creator to edit face, body, hair, clothing, and materials. [Source](https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator)
- For a custom likeness, enable MetaHuman Animator and MetaHuman Animator Depth Processing. Create a MetaHuman Identity from mesh or footage, then use it to create a character. [Source](https://dev.epicgames.com/documentation/metahuman/mesh-to-metahuman?application_version=5.8)
- Assemble the character through the Unreal Engine Cine pipeline. This creates its character Blueprint, and the character can then be placed in a level. [Source](https://dev.epicgames.com/documentation/en-us/metahuman/metahuman-creator)
- Start Mesh to MetaHuman from a genuinely neutral pose. Before solving, check that lips are sealed, eyelids do not intersect, and the face is relaxed and as symmetrical as possible. [Source](https://dev.epicgames.com/documentation/en-us/metahuman/neutral-pose)
- Inspect and correct the highest-detail LOD first. The tool then propagates changes to lower LODs, unless a lower LOD needs a deliberate exception. [Source](https://dev.epicgames.com/documentation/en-us/metahuman/neutral-pose)

### What practitioners say

- One forum practitioner reported losing preview idle animation after placing a MetaHuman in a level. The discussion treats preview animations as separate from an exported character and suggests a dedicated animation asset for testing. (2025-12-24) [Source](https://forums.unrealengine.com/t/quick-tutorial-how-to-use-the-new-metahuman-creator-plugin-in-ue-5-6/2509268)

### Additional evidence

- 2022-06-10: Mesh to MetaHuman was the first major feature of the MetaHuman Plugin for Unreal Engine. It used UE5 landmark tracking to fit MetaHuman topology to a textured scan, sculpt, or modeled facial mesh. It then sent the template mesh to the cloud for best-fit matching and rigging. [Source](https://www.metahuman.com/news/new-release-brings-mesh-to-metahuman-to-unreal-engine-and-much-more?lang=en-US)
- 2022-06-10: The release also made MetaHumans compatible with UE5 character-rigging, animation, and physics features. The custom-mesh result could still be refined in MetaHuman Creator. [Source](https://www.metahuman.com/news/new-release-brings-mesh-to-metahuman-to-unreal-engine-and-much-more?lang=zh-CN)

### Subsequent developments

- 2025-06-03: Unreal Engine 5.6 embedded MetaHuman Creator in the editor. It added parametric body creation and automatically resizing Outfit assets, and expanded real-time performance capture to webcams, supported phones, and audio. [Source](https://www.unrealengine.com/news/unreal-engine-5-6-is-now-available)
- 2026-11-05: Epic scheduled the MetaHuman Creator web application to close. Continued authoring moves to MetaHuman Creator in Unreal Engine 5.6 or later. [Source](https://forums.unrealengine.com/t/metahuman-creator-web-application-is-being-discontinued/2695297)

### Superseded guidance (retained for history)

- 2026-11-05: The web-first MetaHuman Creator workflow is obsolete for continued authoring. Existing characters must be migrated to MetaHuman Creator in Unreal Engine 5.6 or later. [Source](https://forums.unrealengine.com/t/metahuman-creator-web-application-is-being-discontinued/2695297)

### Limits and open questions

- The first-party discontinuation announcement schedules the web application's closure. No separate post-shutdown confirmation page was found. Current Unreal Engine documentation nevertheless describes in-engine MetaHuman Creator as the active workflow.

<!-- Retained base: c5dc32ef4bc3e9400cac75745c7118c5a0230f5e; article blob: b26b0d51546e0ab29c056f5f4060f6ea663605d3 -->
