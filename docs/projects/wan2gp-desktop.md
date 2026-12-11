---
title: "Wan2GP Desktop Launcher"
category: "projects"
date: 2026-09-07
tags: ["project", "wan2gp-desktop"]
aliases: ["Wan2GP Desktop Launcher"]
---

# Wan2GP Desktop Launcher

**Development line:** project:wan2gp-desktop · thread wan2gp-desktop  
**Last event:** 2026-09-07 · 3 dated since 2026-09-06 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Wan2GP Desktop Launcher is a retired Electron wrapper that installed, updated and started Wan2GP on Windows. It had:

- one-click setup
- GPU-aware configuration
- plugin management
- DLSS5 installation controls
- monitoring

It is retired, so new users should use the official WanGP Manager linked by the successor project. Migrate to it; do not start a new Electron-launcher installation.

## Development line

- **2026-09-06 — wan2gp-desktop Desktop Launcher update with DLLS5 integration.** The Desktop Launcher from GKartist75/wan2gp-desktop was labeled as updated with a new DLLS5 feature. The event summary also mentions automatic installation of dependencies, but no dated first-party release note confirms that (see "Still unknown").
- **2026-09-06 — Wan2Gp Desktop v3.4.1 release.** A new version of the Wan2Gp Desktop project was released.
- **2026-09-06 — v3.4.1 release details.**
  - The linked v3.4.1 release was published on 2026-09-05. Its DLSS5 panel always shows all eight runtime files, their versions, and per-file SHA values. (2026-09-05) — <https://github.com/GKartist75/wan2gp-desktop/releases/tag/v3.4.1>
- **2026-09-07 — Wan2GP Desktop Launcher update.** Wan2GP Desktop Launcher v3.4.2 was released as the final Electron edition. It has no functional changes beyond a migration notice to the Tauri edition.

## What changed

In v3.4.1 the DLSS5 panel began listing all eight runtime files, with their versions and per-file SHA values. A later final Electron release retired this edition. The Tauri successor now also sends users to the official WanGP Manager.

## How to use this

1. Do not start a new installation of the retired Electron launcher. Follow the maintained migration path to the official WanGP Manager.
  — <https://github.com/GKartist75/Wan2GP-Desktop-Tauri>

## Best practices

- Treat the Electron launcher as historical software. Migrate to the official WanGP Manager, since the launcher's update path is no longer maintained.
  — <https://github.com/GKartist75/Wan2GP-Desktop-Tauri>

## Superseded by this

- Using Wan2GP Desktop Launcher Electron as an actively maintained launcher is obsolete.
  — <https://github.com/GKartist75/wan2gp-desktop/releases>

## Still unknown

- No dated first-party release note ties the reviewed 2026-09-06 launcher update to automatic dependency installation.
- The v3.4.1 release is dated 2026-09-05, not 2026-09-06. It is connected to the reviewed same-day event only through the release detail given above.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/GKartist75/wan2gp-desktop/releases/tag/v3.4.1 | Release v3.4.1 · GKartist75/wan2gp-desktop · GitHub | 2026-12-11 |
| https://github.com/GKartist75/wan2gp-desktop/releases | Releases · GKartist75/wan2gp-desktop · GitHub | 2026-12-11 |
| https://github.com/GKartist75/wan2gp-desktop | GitHub - GKartist75/wan2gp-desktop: wan2gp desktop launcher. To install, update, and start wan2gp · GitHub | 2026-12-11 |
| https://github.com/GKartist75/Wan2GP-Desktop-Tauri | GitHub - GKartist75/Wan2GP-Desktop-Tauri: Wan2GP Desktop Launcher — Windows, Linux and macOS \(Tauri\) — one-click install, per-GPU kernels, Auto-Tune · GitHub | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:wan2gp-desktop, thread wan2gp-desktop, 3 dated events 2026-09-06 → 2026-09-07.
- **Practical note:** Do not start a new Electron-launcher installation; migrate to the official WanGP Manager (see the usage and practice sections above).
- **Confidence:** medium. The dated "Superseded by this" entry is the authority for what is obsolete.
