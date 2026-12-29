---
title: RealityScan — Mobile Photogrammetry Launch and Release
category: projects
date: 2022-12-05
tags: [mobile-photogrammetry-launch-and-release, project, realityscan, realityscan_beta_launch]
aliases: ["RealityScan"]
---

# RealityScan — Mobile Photogrammetry Launch and Release

**Development line:** `project:realityscan` · thread `mobile-photogrammetry-launch-and-release`  
**Last event:** 2022-12-05 · 2 dated since 2022-04-04 · **Researched:** 2026-09-04 · confidence: high

## What it is

RealityScan is a tool for 3D asset creators: the mobile app captures an object as a series of photos and processes the model in the cloud; the desktop version works with photos and laser scans. The mobile version requires iOS 16+ or Android 7+ with ARCore; the desktop version is free up to $1 million in annual revenue. Verdict: the mobile version suits quick object capture; for precise capture and large datasets, RealityScan Desktop is needed.

## Development line

- **2022-04-04 — RealityScan Beta Was Introduced.** A limited beta of the mobile RealityScan began — 10,000 TestFlight places, processing of photos into a 3D model and export via Sketchfab.
- **2022-12-05 — RealityScan Reached Public Availability.** The app left beta as a free iOS/iPadOS version; at release Android was not yet supported.

## What changed

2022-04-04: a limited beta of the mobile RealityScan began — 10,000 TestFlight places, processing of photos into a 3D model and export via Sketchfab. 2022-12-05: the app left beta as a free iOS/iPadOS version; at release Android was not yet supported. 2023-06-20: the mobile version became available on Android and gained a step-by-step workflow; Epic reported more than 200,000 downloads of the iOS version. 2024-06-24: RealityScan Mobile 1.5 added local model download, optional publishing to Sketchfab, and OBJ export on iOS or GLB on Android. 2025-06-17: the professional RealityCapture was renamed RealityScan; RealityScan 2.0 became the desktop product, and the phone app became RealityScan Mobile. 2026-06-24: RealityScan 2.2 added hardware-accelerated reconstruction on supported AMD Radeon and Ryzen AI Max on Windows.

## How to use this

From 2022-12-05, practitioners could treat RealityScan as a publicly available mobile photogrammetry option rather than only a newly announced beta.

1. Check device compatibility: iOS 16+ or Android 7+ with ARCore, then install the app and sign in to an Epic Games account.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/RealityScan-System-Requirements-and-Installation?lang=en-US>
2. Create a project in Augmented Reality Mode and go around the object in several arcs at different heights; the capture limit is 300 frames.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
3. Review the point cloud, limit the reconstruction region, start processing and wait for the Processed status.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
4. Open View/Edit Scan, crop the result and export the model to the device or send it to Sketchfab.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
5. For desktop processing, install the required version via the RealityScan tab in the Epic Games Launcher.
  — <https://dev.epicgames.com/documentation/en-us/realityscan/getting-realityscan>

## Best practices

- Keep the object in frame for at least half the frame and ensure high overlapping coverage from all available sides: areas that are invisible in several frames will not make it into the model.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
- Do not switch to another app during upload and initial analysis, so as not to interrupt the capture workflow.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
- Before processing, exclude the background and extra points from the reconstruction region: everything outside the region is not reconstructed.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide>
- For controlled capture, use Camera Control Mode and keep constant lighting and flash settings within one session.
  — <https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-mobile-1-6-release-notes?lang=en-US>

## Superseded by this

- 2022-04-04: the limited TestFlight beta and the promise of a future iOS Early Access were replaced by the public mobile app.
- 2022-12-05: the iOS-only status is outdated after the Android release on 2023-06-20.
- 2022-12-05: mandatory export via Sketchfab is outdated after RealityScan Mobile 1.5 of 2024-06-24, which added local model download.
- 2025-06-17: RealityCapture as the current name of the desktop product was replaced by RealityScan; the old name remains only for legacy versions and licences.

## Still unknown

- The events of 2022-04-04 and 2022-12-05 belong to one mobile line of RealityScan; the desktop RealityScan appeared under this name only after RealityCapture was renamed in 2025.

## Sources

| source | title | read |
|---|---|---|
| https://www.capturingreality.com/introducing-realityscan | Introducing RealityScan: Now in Limited Beta | 2026-09-05 |
| https://habr.com/ru/news/t/703566/ | Мобильный 3D-сканер RealityScan от Epic Games вышел из беты и доступен в App Store | 2026-09-05 |
| https://forums.unrealengine.com/t/realityscan-is-now-free-to-download-on-ios/717656 | RealityScan is now free to download on iOS | 2026-09-05 |
| https://forums.unrealengine.com/t/realityscan-is-now-available-for-android-devices/1204921 | RealityScan is now available for Android devices! | 2026-09-05 |
| https://forums.unrealengine.com/t/realityscan-1-5-0-release-notes/1914888 | RealityScan 1.5.0 Release Notes | 2026-09-05 |
| https://www.realityscan.com/news/realityscan-20-new-release-brings-powerful-new-features-to-a-rebranded-realitycapture | RealityScan 2.0: New release brings powerful new features to a rebranded RealityCapture | 2026-09-05 |
| https://www.realityscan.com/news/realityscan-2-2-is-here-with-full-amd-gpu-support-download-today | RealityScan 2.2 is here with full AMD GPU support—download today | 2026-09-05 |
| https://dev.epicgames.com/documentation/realityscan-mobile/RealityScan-System-Requirements-and-Installation?lang=en-US | RealityScan System Requirements and Setup | 2026-09-05 |
| https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-step-by-step-guide | RealityScan Step by Step Guide | 2026-09-05 |
| https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-mobile-1-6-release-notes?lang=en-US | RealityScan Mobile 1.6 Release Notes | 2026-09-05 |
| https://dev.epicgames.com/documentation/en-us/realityscan/getting-realityscan | Getting RealityScan | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:realityscan`, thread `mobile-photogrammetry-launch-and-release`, 2 dated events 2022-04-04 → 2022-12-05.
- **Practical note:** From 2022-12-05, practitioners could treat RealityScan as a publicly available mobile photogrammetry option rather than only a newly announced beta.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
