---
title: Comfy-MSS
category: projects

tags: [comfy-mss, comfy-mss-development, project]
aliases: ["Comfy-MSS"]
---

# Comfy-MSS

**Development line:** `project:comfy-mss` · thread `comfy-mss-development`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: high

## What it is

Comfy-MSS is a set of ComfyUI custom nodes on top of pymss for separating AUDIO into vocals and instrumental stems.

Features: MSS and VR/UVR separation, custom MSST models, batch loading, ensemble, phase inversion, normalization and saving WAV/FLAC/MP3.

Limitation: the custom route supports only MSST, and v1.0.x graphs are incompatible with v1.1.0+ because of the renaming of node types.

Verdict: this is the fuller route for stem separation in ComfyUI, but updating to 1.1 requires rebuilding old graphs.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

2026-07-06 — Comfy-MSS was documented as a package for separating ComfyUI AUDIO into vocal and instrumental stems via MSS and VR/UVR models, with ensemble, normalization and phase-invert.

2026-05-31 — tag 1.0.0 was published. 2026-06-03 — tag 1.0.1 pinned the package version. 2026-06-13 — 1.0.2 updated the pymss dependency to 2.0.6. 2026-06-28 — 1.0.3 reworked the nodes and normalized the handling of interface width. 2026-08-03 — 1.0.4 aligned custom models with pymss: a separate directory with a weight file and YAML is needed; VR/UVR were excluded from Custom MSS Separate. 2026-08-11 — 1.1.0 renamed node types and made 1.0.x graphs incompatible.

## How to use this

As of 2026-07-06, make no practitioner workflow change from these links alone; wait for sourced release or post-content evidence before adopting or documenting Comfy-MSS usage.

1. Install the repository into `ComfyUI/custom_nodes` and install `pymss` in the same Python environment that ComfyUI uses; then restart ComfyUI.
  — <https://github.com/pymss-project/comfy-mss>
2. Feed AUDIO into `MSS Separate` or `VR Separate`, choose the directory model, device and download source; a missing model is downloaded automatically by default.
  — <https://github.com/pymss-project/comfy-mss>
3. For a series of files, use `Load Audio Batch` and the list variant of the separator; subsequent nodes run on each list item.
  — <https://github.com/pymss-project/comfy-mss>
4. For your own MSST model, put the weight file and `.yaml` into a separate subfolder `<pymss_model_dir>/custom`, then click `Refresh Models`.
  — <https://github.com/pymss-project/comfy-mss>
5. Save the resulting stems through `Save Audio`; WAV, FLAC and MP3 are available at 32/44.1/48 kHz.
  — <https://github.com/pymss-project/comfy-mss>

## Best practices

- Before updating to 1.1.0, save and rebuild the v1.0.x graphs: the renaming of node types makes them incompatible.
  — <https://github.com/pymss-project/comfy-mss/blob/main/README.md>
- Leave `chunk_size` and `overlap_size` at Default until a verified setting is needed: then the YAML values of the selected model apply.
  — <https://github.com/pymss-project/comfy-mss>
- For portable workflows, do not hard-code machine paths: use the standard `ComfyUI/models/pymss` directory, the `COMFY_MSS_MODEL_DIR`/`PYMSS_MODEL_DIR` variables, or extra model paths.
  — <https://github.com/pymss-project/comfy-mss>

## Superseded by this

- 2026-08-03 — the earlier practice of arbitrary custom layout is replaced by the requirement of a separate folder with a supported weight file and YAML; VR/UVR no longer belong to Custom MSS Separate.
- 2026-08-11 — v1.0.x workflows are obsolete for 1.1.0+ and must be rebuilt because of the renaming of node types.

## Still unknown

- The package does not publish GitHub Releases; the dates and scope of its versions are confirmed by tags, not by separate release notes.
- The 2026-07-06 point is the date of independent documentation of Comfy-MSS, not a confirmed release of the package itself.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/pymss-project/comfy-mss | pymss-project/comfy-mss — ComfyUI custom nodes for music source separation | 2026-09-05 |
| https://github.com/pymss-project/comfy-mss/blob/main/README.md | Comfy-MSS README | 2026-09-05 |
| https://github.com/pymss-project/comfy-mss/tags | Comfy-MSS tags and dated changes | 2026-09-05 |
| https://pypi.org/project/pymss/ | pymss on PyPI | 2026-09-05 |
| https://github.com/SlavaSexton/ComfyUI-Agent-Kit/blob/master/CHANGELOG.md | ComfyUI-Agent-Kit changelog 2.3.0 | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:comfy-mss`, thread `comfy-mss-development`, 0 dated events - → -.
- **Practical note:** As of 2026-07-06, make no practitioner workflow change from these links alone; wait for sourced release or post-content evidence before adopting or documenting Comfy-MSS usage.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
