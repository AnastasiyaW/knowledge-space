---
title: "ChatGPT"
category: "projects"
date: 2026-12-07
tags: ["chatgpt", "chatgpt-phone-access", "chatgpt-product-development", "chatgpt_features", "chatgpt_image_editing", "jeep-cherokee-1994-chatgpt-integration", "project"]
aliases: ["ChatGPT"]
---

# ChatGPT

ChatGPT is OpenAI's chat assistant; this page follows its feature updates and a hobby 1994 Jeep Cherokee wired to AI agents.

**Development line:** project:jeep-cherokee-1994-chatgpt-integration · thread chatgpt-product-development  
**Last event:** 2026-12-07 · 7 dated since 2023-08-04 · **Researched:** 2026-12-08 · confidence: medium

## What it is

The Jeep Cherokee 1994 ChatGPT integration is a hobby vehicle-electronics prototype for makers. It uses an ESP32, relay boards and an MCP server to expose selected Cherokee controls to AI agents. It covers engine start, lights, windows, locks, wipers, fuel information and automations. It is not a Jeep or OpenAI product.

Public reporting describes 41 functions and 44 tapped wires. No safety certification and no reproducible release have been published. Use it as a reference for experimental, non-driving vehicle automation, not as a road-ready design.

## Development line

- **2023-08-04 — OpenAI published a ChatGPT feature update.** On 2023-08-04, OpenAI published a first-party ChatGPT feature announcement (linked). It is a feature-development item, but we have not seen its text. Its capability, audience and rollout status are unknown.
- **2023-09-25 — OpenAI introduced multimodal interaction in ChatGPT.** On 2023-09-25, OpenAI announced that ChatGPT would accept visual and audio input and give spoken responses. That took the product beyond typed chat. The announcement described a rollout, not a later state.
- **2024-04-02 — OpenAI documented DALL·E image editing in ChatGPT.** On 2024-04-02, the linked OpenAI help documentation described an image-editing workflow using DALL·E. Together with the linked announcement, it makes image editing a ChatGPT capability. Precise account eligibility is not established.
- **2024-12-21 — OpenAI announced phone access for ChatGPT.** On 2024-12-21, the linked OpenAI announcement described accessing ChatGPT by phone. It added a separate access channel. Geographic availability and calling conditions are not verified.
- **2025-07-30 — OpenAI introduced Study Mode in ChatGPT.** On 2025-07-30, OpenAI published the linked Study Mode announcement. The mode guides learning rather than only giving direct answers. The link alone does not establish plan or regional availability.
- **2026-12-01 — ChatGPT update.** A video documenting the prototype was published. It presents the Jeep control layer as usable by multiple AI agents, not only ChatGPT.
- **2026-12-07 — Owner connects 1994 Jeep Cherokee to ChatGPT via ESP-32.** A hobbyist reported linking ChatGPT or Claude to a 1994 Jeep Cherokee through an ESP-32 microcontroller and relays wired to 44 circuits. That gives control of starting, fuel checks, washer, headlights and windows, plus smartphone control and automations. The same person had earlier used Claude and Codex to modify the Jeep's firmware so it passed California emissions testing.
  - The architecture is an ESP32 and relay boards connected to 44 wires, with an MCP server exposing 41 functions. Stated safeguards: no brake or steering control, remote start blocked when the key is on or the vehicle is moving, and a 15-minute remote-start shutoff. (2026-12-03) — <https://www.motorbiscuit.com/he-wanted-tesla-tricks-in-his-1994-jeep-cherokee-so-he-turned-to-ai/>
  - A report from the same week says the relay system operates windows, mirrors, lights and ignition, after AI summarized a 348-page factory wiring manual. It also describes smartphone control for HVAC, cruise control and media, plus Bluetooth-proximity automations. (2026-12-02) — <https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding>

## What changed

The project moved from AI-assisted work on the vehicle's original computer to a relay-based control layer that multiple AI agents can use through MCP. Public reporting says an ESP32 replaced an earlier Arduino Nano approach. No hardware kit, source repository or exact model version has been released.

## How to use this

1. For the existing prototype, connect an authorized MCP-capable agent to the hosted control server, not directly to vehicle wiring.
  — <https://www.tomshardware.com/tech-industry/artificial-intelligence/1994-jeep-cherokee-hacked-with-claude-now-has-ai-controlled-electronics-chatgpt-or-any-ai-can-be-used-to-operate-wipers-and-lights-monitor-fuel-and-more>
2. Use only the exposed functions, such as lights, windows, fuel information and permitted engine controls. The reported implementation excludes brake and steering control.
  — <https://www.motorbiscuit.com/he-wanted-tesla-tricks-in-his-1994-jeep-cherokee-so-he-turned-to-ai/>

## Best practices

- Do not copy the full build as a general vehicle-control recipe. The builder reportedly does not recommend it, and the public account records electrical shorts and redesign work.
  — <https://www.motorbiscuit.com/he-wanted-tesla-tricks-in-his-1994-jeep-cherokee-so-he-turned-to-ai/>
- Keep direct vehicle control small. The reported design excludes brakes and steering and uses interlocks for remote start.
  — <https://www.motorbiscuit.com/he-wanted-tesla-tricks-in-his-1994-jeep-cherokee-so-he-turned-to-ai/>

## What practitioners say

- One practitioner contrasted the Cherokee's relay-friendly, one-wire control circuits with newer vehicles that use serial data buses. His warning: the approach is not a direct template for a modern car. (2026-12-03)
  — <https://news.ycombinator.com/item?id=50736151>
- Others questioned handing a moving vehicle to an AI system. They noted that remote-start hardware and ECU modification existed before this prototype, and saw AI help with hardware work as the new part. (2026-12-03)
  — <https://news.ycombinator.com/item?id=50736151>

## Superseded by this

- An Arduino Nano-only implementation is no longer the reported control hardware. Later coverage describes an ESP32-based central controller.
  — <https://www.tomshardware.com/tech-industry/artificial-intelligence/1994-jeep-cherokee-hacked-with-claude-now-has-ai-controlled-electronics-chatgpt-or-any-ai-can-be-used-to-operate-wipers-and-lights-monitor-fuel-and-more>

## Still unknown

- No first-party repository, wiring diagram, firmware image, MCP server configuration, safety analysis or reproducible installation instructions were located.
- Public reporting does not give the exact ChatGPT, Claude or other model versions, the command-validation rules, the authentication implementation or any independent testing.
- The earlier emissions-related firmware modification comes from secondary reporting. Its technical details and legal status were not independently established.
- No qualified Simplified Chinese source about this specific prototype was found.

## Sources

| source | title | read |
|---|---|---|
| https://www.youtube.com/watch?v=txfds2ITta8 | Claude built my 1994 Jeep a brain. Now any AI can use it. | 2026-12-08 |
| https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding | Man Hooks Up His 1994 Jeep Cherokee to ChatGPT and the Results Are Astounding | 2026-12-08 |
| https://www.tomshardware.com/tech-industry/artificial-intelligence/1994-jeep-cherokee-hacked-with-claude-now-has-ai-controlled-electronics-chatgpt-or-any-ai-can-be-used-to-operate-wipers-and-lights-monitor-fuel-and-more | 32-year-old 1994 Jeep Cherokee transformed into an AI-controlled car with Claude-designed central computer — ChatGPT or any AI can be used to operate wipers and lights, monitor fuel, and more | 2026-12-08 |
| https://www.motorbiscuit.com/he-wanted-tesla-tricks-in-his-1994-jeep-cherokee-so-he-turned-to-ai/ | He Wanted Tesla Tricks in His 1994 Jeep Cherokee, So He Turned to AI | 2026-12-08 |
| https://news.ycombinator.com/item?id=50736151 | Man hooks up his 1994 Jeep Cherokee to ChatGPT | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:jeep-cherokee-1994-chatgpt-integration, thread chatgpt-product-development, 7 dated events 2023-08-04 → 2026-12-07.
- **Practical note:** the usage and practice sections above carry the sources and the limits.
- **Confidence:** medium. The dated supersedes above are the authority for what is obsolete.
