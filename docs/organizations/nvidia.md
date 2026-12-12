---
title: "NVIDIA — AI and Accelerated Computing Platform"
category: "organizations"
date: 2026-11-21
tags: ["ai-and-accelerated-computing-platform", "drivers", "nvidia", "nvidia-ace", "nvidia_3d_photo_reconstruction", "nvidia_drivers", "nvidia_ediffi", "nvidia_neuralangelo_launch", "nvidia_open_source_drivers", "nvidia_rtx_40_super", "nvidia_streaming_sortformer", "organization", "unirelight"]
aliases: ["NVIDIA", "Nvidia"]
---

# NVIDIA — AI and Accelerated Computing Platform

NVIDIA is an AI and accelerated computing platform, an alternative to AMD ROCm and Google Cloud TPUs for training and serving large models.

**Development line:** organization:nvidia · thread ai-and-accelerated-computing-platform  
**Last event:** 2026-11-21 · 15 dated since 2022-03-28 · **Researched:** 2026-11-22 · confidence: medium

## What it is

AI and Accelerated Computing Platform is NVIDIA's stack of accelerated computing hardware, software and model research. It competes with AMD ROCm and Google Cloud TPUs for organizations that train and serve large machine learning workloads.

What it does:

- Distributed model-parallel training across GPU clusters
- Inference serving through CUDA and TensorRT
- Foundational research into model architectures
- Dynamic context management for autonomous agents

Scaling efficiency depends on Key-Value cache memory bandwidth during generation. Without structured context compaction, throughput hits a bottleneck. It is still the main production target for enterprise deep learning, and brute-force memory scaling is now under more architectural scrutiny.

## Development line

- **2022-03-28 — NVIDIA Demonstrated 3D Reconstruction From Photographs.** On 2022-03-28, NVIDIA published a video demonstration of 3D reconstruction from photographs. It was a separate image-to-3D research step in the company's development line.
- **2022-11-03 — NVIDIA Presented eDiffi for Generative Image Synthesis.** On 2022-11-03, NVIDIA published eDiffi as a separate generative-image research project. It extended the company's visible AI research into image synthesis.
- **2023-03-02 — NVIDIA Released a Game Ready Driver for Atomic Heart and The Finals.** On 2023-03-02, NVIDIA published a GeForce Game Ready Driver for Atomic Heart and the closed beta of The Finals, with DLSS 3 named in the release. It carried RTX features to users through a production driver update.
- **2023-05-04 — NVIDIA Highlighted Graphics Research Advancing Generative AI.** On 2023-05-04, NVIDIA highlighted graphics-research advances aimed at generative AI. Generative AI became a clear direction in the company's graphics research.
- **2023-05-24 — NVIDIA and Microsoft Expanded AI Support for Windows RTX Systems.** On 2023-05-24, NVIDIA and Microsoft announced work to expand AI development and deployment on Windows systems with RTX hardware. It tied NVIDIA's local AI platform closer to Windows developers.
- **2023-06-01 — NVIDIA Introduced Neuralangelo for AI-Based 3D Reconstruction.** On 2023-06-01, NVIDIA introduced Neuralangelo, an AI research system for 3D reconstruction. It became a named milestone in NVIDIA's work on recovering 3D scenes from visual inputs.
- **2023-10-19 — NVIDIA Published TensorRT Support for Stable Diffusion WebUI.** On 2023-10-19, NVIDIA published release materials covering a Game Ready Driver, the Stable-Diffusion-WebUI-TensorRT extension and its support documentation. TensorRT acceleration of Stable Diffusion now fit into a concrete GeForce user workflow.
- **2024-01-09 — Coverage Documented NVIDIA's GeForce RTX 4070 SUPER Launch.** On 2024-01-09, linked coverage described the GeForce RTX 4070 SUPER at a listed US price of $599, with an upgraded AD104 GPU. The announcement refreshed the RTX 40-series consumer line.
- **2024-03-19 — NVIDIA Showcased ACE AI Characters at GDC and GTC 2024.** On 2024-03-19, NVIDIA showed ACE demonstrations of AI-driven characters for games and applications at GDC and GTC 2024. It was a visible step toward putting NVIDIA's generative AI into interactive characters.
- **2024-07-18 — NVIDIA Transitioned Toward Fully Open-Source GPU Kernel Modules.** On 2024-07-18, NVIDIA announced that its GPU driver strategy was moving fully to open-source kernel modules. The open kernel-module path became central to its supported Linux driver work.
- **2025-07-07 — NVIDIA Research Presented UniRelight.** On 2025-07-07, NVIDIA's Toronto AI Lab presented UniRelight, a visual relighting research system. It was a separate research release on controllable scene appearance and lighting.
- **2025-08-22 — NVIDIA Released Streaming Sortformer for Real-Time Speaker Diarization.** On 2025-08-22, NVIDIA published Streaming Sortformer, which identifies speakers in real time in meetings, calls and voice applications. NVIDIA also published the diar\_streaming\_sortformer\_4spk-v2 model, which adds a deployable streaming diarization capability to its speech AI line.
- **2026-11-21 — NYT reports employee accounts of Jensen Huang's management style at NVIDIA.** A New York Times report published on 2026-11-20 quotes current and former NVIDIA employees. They describe demeaning treatment and intimidating remarks from CEO Jensen Huang, while others describe his sincere care and support. The report also says Huang believed employees' NVIDIA stock wealth reduced their financial motivation.
- **2026-11-21 — Nvidia shares drop 14% amid reports of early SEC reporting review.** Nvidia shares fell 14% on a Friday. That extended a seven-trading-day and seven-week losing streak, which cut the stock about 46% and market value by roughly $2.6 trillion. The drop coincided with reports of an early-stage SEC review. It includes questions about a revenue accounting change that removed Singapore from the geographic breakdown. The review does not by itself establish a violation.
- **2026-11-21 — Nvidia researchers argue huge AI context windows are a dead end.** Nvidia researchers argue that language models often do not need their full context windows. They propose periodic summaries and targeted keyword search instead, which in tests usually matched full-context results at lower cost. The team also proposes a new class of models that works with short notes instead of long context.
- **2026-11-21 — other reporting on this date.**
  - The New York Times report published on 2026-11-20 sets out contrasting internal views of Jensen Huang's management style. It describes intense public critiques alongside high employee retention. It also notes Huang's remark that large employee wealth from stock gains reduced the usual financial incentives. (2026-11-20) — <https://www.nytimes.com/2026/11/20/technology/jensen-huang-nvidia-culture.html>
  - Financial coverage says the 14% drop came during a seven-week losing streak that totals a 46% decline and erased about $2.6 trillion in market capitalization. It followed an SEC inquiry into revenue accounting changes, where Singapore was removed as a separate geographic category. (2026-11-21) — <https://mltimes.ai/sec-proveryaet-otchetnost-nvidia-aktsii-kompanii-poteryali-4/>
  - The research is the NVIDIA preprint 'You don't need long context' by Peter Belcak, Pavlo Molchanov and co-authors. It tests End-of-Context Compaction \(EoCC\) on 13 benchmarks \(including SWE-bench Verified and Terminal-Bench 2.1\). Periodic compaction matches full-context accuracy on frontier models and cuts serving costs by 2x to 9x. That leads to the proposal of Semantic State Space Models \(SSSMs\). (2026-11-21) — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>

## What changed

NVIDIA moved from GPU hardware acceleration toward system-level optimization. Runtime libraries now sit alongside foundational research into algorithmic efficiency. Attention has shifted to inference cost: the research analyzes what wide attention windows cost to compute and proposes structured compaction instead of brute-force context scaling. Governance and geographic reporting practices are now under regulatory scrutiny. Leadership style keeps shaping how the company executes under high market expectations.

## How to use this

1. Profile inference memory use and watch Key-Value cache growth across long conversations or agent runs.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>
2. Implement End-of-Context Compaction \(EoCC\): generate rolling semantic summaries and update an external state ledger before the context reaches its token limit.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>
3. Use targeted keyword and retrieval lookups with compact notes, so raw terminal output and conversation history stay out of the model context.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>

## Best practices

- Compact context periodically in autonomous agent pipelines. It keeps benchmark accuracy and cuts inference serving costs by 2x to 9x.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>
- Build long-horizon agent workflows on semantic state tracking and short notes, not on brute-force multi-hundred-thousand-token attention windows.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>

## Superseded by this

- The idea that long-horizon reasoning and agentic memory require context windows of millions of raw tokens.
  — <https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/>

## Still unknown

- The label 'AI and Accelerated Computing Platform' is generic. It groups unrelated developments at NVIDIA Corporation: executive culture, SEC scrutiny of financial accounting, and foundational machine learning research.
- The Chinese-language article permalinks and the direct arXiv preprint IDs were hidden behind search redirects. We could not confirm that they return a live HTTP 200, so the Chinese research lane is a gap.

## Sources

| source | title | read |
|---|---|---|
| https://the-decoder.com/nvidia-researchers-argue-huge-ai-context-windows-are-a-dead-end/ | Nvidia researchers argue huge AI context windows are a dead end | 2026-11-22 |
| https://www.nytimes.com/2026/11/20/technology/jensen-huang-nvidia-culture.html | NYT reports employee accounts of Jensen Huang's management style at NVIDIA | 2026-11-22 |
| https://mltimes.ai/sec-proveryaet-otchetnost-nvidia-aktsii-kompanii-poteryali-4/ | Nvidia shares drop 14% amid reports of early SEC reporting review | 2026-11-22 |

## Agent brief {#agent-brief}

- **Subject:** organization:nvidia, thread ai-and-accelerated-computing-platform, 15 dated events 2022-03-28 → 2026-11-21.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:6e6a4db5a782f8f3f87e12c1822b67f673d7e7b9b0fd1c3fb2d4d3fce6726d08 -->
## 2026-11-23 — Nvidia faces criminal liability risk over China chip smuggling reports

Reports point to possible criminal liability and revenue forfeiture for Nvidia over illicit diversion of accelerated computing hardware into China.

## 2026-11-23 — Nvidia board reinstates Jensen Huang as CEO

Nvidia's board of directors voted to restore Jensen Huang as chief executive after an eleven-day absence.

## 2026-11-23 — Jensen Huang returns as Nvidia CEO

Jensen Huang is back at the head of Nvidia. The board of directors agreed to reinstate him as president and chief executive.

## 2026-11-23 — Nvidia board restores Jensen Huang as president, CEO, and director

Nvidia's board of directors voted unanimously to reinstate Jensen Huang as president, CEO, and board member. It did so after consulting federal officials.

## 2026-11-23 — Nvidia board announces reinstatement of Jensen Huang

An official announcement confirmed the unanimous board vote that returns Jensen Huang to the presidency, the CEO office, and the board of directors.

## 2026-11-23 — Jensen Huang reinstated as Nvidia CEO

Nvidia announced that its board of directors reinstated Jensen Huang as President and CEO. This ends Colette Kress's interim leadership.

## 2026-11-23 — Nvidia confirms return of Jensen Huang as chief executive

Nvidia confirmed that Jensen Huang is reappointed as chief executive after eleven days under interim management.

## 2026-11-23 — Nvidia reinstates Jensen Huang as president and CEO

Nvidia's board restored Jensen Huang to his executive and board positions. Colette Kress went back to her role as CFO.

## 2026-11-23 — Jensen Huang reinstated as CEO amid ongoing inquiry

Nvidia's board unanimously reinstated Jensen Huang as CEO. An independent investigation into external contacts continues.

## 2026-11-23 — Nvidia board restores Jensen Huang to leadership roles

Nvidia's board voted unanimously to reinstate Jensen Huang as president, CEO, and director. The inquiries go on separately.

## 2026-11-23 — Nvidia board reinstates Jensen Huang to executive posts

Jensen Huang is again Nvidia's president, CEO, and board director, less than two weeks after his resignation.

## 2026-11-23 — Nvidia board reinstates Jensen Huang after federal consultation

Nvidia's board voted unanimously to reinstate Jensen Huang as CEO. Government officials had assured the board that his return poses no national security risk.

## 2026-11-23 — Nvidia board reinstates Jensen Huang after brief hiatus

Jensen Huang resumed his positions as president, CEO, and board director. His departure lasted eleven days.

## 2026-11-23 — Nvidia board returns Jensen Huang to CEO post

Nvidia's board unanimously returned Jensen Huang to the CEO role after consulting US authorities. That ended the external search.

## 2026-11-23 — Jensen Huang returns as Nvidia CEO as interim term concludes

Nvidia reinstated Jensen Huang as president, CEO, and director. Interim CEO Colette Kress returned to her CFO role, and the independent inquiries continue.

## 2026-11-23 — Nvidia board reinstates Jensen Huang as President and CEO

Nvidia's board reinstated Jensen Huang as President and CEO. It found that his return presents no national security threat, and the stock valuation rebounded.

## 2026-11-23 — Nvidia shares rebound following CEO reinstatement

Nvidia's market capitalization recovered sharply. Shares rose substantially after the board decided to reinstate Jensen Huang.

### Usage and practices

- Check the official company newsroom and SEC filings for leadership stability and compliance disclosures before signing multi-year enterprise platform contracts. [Source](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)
- Set up multi-vendor contingency plans and audit export compliance documents across hardware supply chains, so regulatory enforcement does not disrupt operations. [Source](https://3dnews.ru/1151665/nvidia-grozit-ugolovka-u-kompanii-mogut-otnyat-viruchku-ot-kontrabandi-chipov-v-kitay)

### Additional evidence

- 2026-11-23: The official announcement confirms the board voted unanimously to restore Huang to all executive and director roles. Senior federal authorities were consulted and concluded his return presents no national security concern. Interim leader Colette Kress resumes CFO duties full-time. [Source](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)
- 2026-11-23: The board concluded that reinstating Huang served the best interests of shareholders and key partners. This ended Colette Kress's interim CEO appointment after eleven days. [Source](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)
- 2026-11-23: Huang's absence lasted eleven days after his initial departure. In that time the board briefly considered an external executive search before moving to reinstate him. [Source](https://the-decoder.com/nvidia-tried-life-without-jensen-huang-and-it-lasted-about-two-weeks/)
- 2026-11-23: The reversal followed direct engagement with federal authorities. It overturned a search mandate that had been started with an executive recruitment firm. [Source](https://mltimes.ai/sovet-direktorov-nvidia-vernul-dzhensena-huanga-na-post-ceo/)
- 2026-11-23: The independent inquiry into external intelligence contacts will run alongside Huang's restored executive duties. Market capitalization rebounded quickly. [Source](https://www.ft.com/content/08914b05-bbfa-478d-b38a-549acfc1aae6)
- 2026-11-23: Federal scrutiny focuses on proceeds from illicit grey-market diversion and transshipment of restricted computing hardware into China. [Source](https://3dnews.ru/1151665/nvidia-grozit-ugolovka-u-kompanii-mogut-otnyat-viruchku-ot-kontrabandi-chipov-v-kitay)

### Subsequent developments

- 2026-11-12: Jensen Huang resigned as President, CEO, and board director of Nvidia after disclosures about personal conduct and foreign intelligence inquiries. The board named CFO Colette Kress interim CEO. [Source](https://www.ft.com/content/08914b05-bbfa-478d-b38a-549acfc1aae6)

### Superseded guidance (retained for history)

- 2026-11-23: Interim leadership under CFO Colette Kress, with an active external search for a new chief executive officer. [Source](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)

### Limits and open questions

- This page covers NVIDIA leadership governance and export compliance events together with datacenter computing platform architecture.
- The full scope and final legal conclusions of the independent inquiry into foreign intelligence contacts and China chip smuggling criminal liability are still pending.
- Searches in Simplified Chinese returned only redirect endpoints from financial aggregators, with no verified canonical article URLs. There is no verified primary Chinese citation.


<!-- Retained base: 6f83c700e23f64ccaea079756d0c8701f03eb3ec; article blob: 466c38ab3ea804ad919e519d730ab57bfaa8bb87 -->

<!-- live-update:d10194742c7e10392756c63a89e0cbbfd964285a709092dc5911b32708925b0a -->
# NVIDIA and partners plan Israel AI-factory expansion

NVIDIA and partners plan Israel AI-factory expansion with more than 200,000 GPUs for AI infrastructure through 2030.

### Usage and practices

- Deployment model: choose bare metal, virtualized or public cloud, then check the AI Enterprise support matrix for the supported GPU, platform and operating-system configuration. [Source](https://docs.nvidia.com/ai-enterprise/support-matrix/latest/index.html)
- On-premises systems: choose an NVIDIA-Certified Data Center or Edge System supported by the relevant AI Enterprise release, then follow its deployment documentation. [Source](https://docs.nvidia.com/certification-technology/certified-systems)
- Complete configuration: check the server, GPU, network and software against the published support matrix before deployment. Supported combinations differ by deployment model. [Source](https://docs.nvidia.com/ai-enterprise/support-matrix/latest/index.html)
- Certified systems: use them for on-premises AI Enterprise deployments, and check the operating-system, virtualization and cloud-partner documentation for compatible hardware and software. [Source](https://docs.nvidia.com/certification-technology/certified-systems)

### Subsequent developments

- 2025-10-20: Nebius opened an Israel AI cloud deployment with 4,000 NVIDIA HGX B200 systems, Quantum InfiniBand, NVIDIA AI Enterprise, NIM microservices and NeMo tools for training, fine-tuning and inference. [Source](https://assets.nebius.com/assets/2390271d-7d70-493a-b810-80eaef6140c7/20251020%20Nebius%20brings%20NVIDIA%20Blackwell%20to%20Israel%20with%20one%20of%20the%20country%E2%80%99s%20first%20AI%20Infrastructure%20deployments.pdf?cache-buster=2025-10-20T11%3A35%3A20.081Z#page=1)

### Additional evidence

- 2026-11-30: The Israel deployment announced by NVIDIA covers more than 200,000 Blackwell and Rubin GPUs across four partners. Capacity is planned to come online in phases through 2030. NVIDIA names DSX as the full-stack platform, along with Grace Blackwell and Vera Rubin systems, Spectrum-6 Ethernet, Quantum-X800 InfiniBand, BlueField-4 DPUs and ConnectX-9 SuperNICs. [Source](https://nvidianews.nvidia.com/news/nvidia-and-partners-power-israels-ai-infrastructure-buildout)

### Limits and open questions

- “AI and Accelerated Computing Platform” is a broad platform label, not a uniquely bounded NVIDIA product. The cited announcement does not establish partner-specific availability, pricing, service commitments or delivered capacity.
- The announced Israel capacity is forward-looking and depends on partner deployments. The cited announcement does not establish completed deployment totals.

<!-- Retained base: 7dcb5129d4168bb805341f3cd0b986520ca09a1a; article blob: 7a7cc3022eae860a802bf21e2071c510a0552733 -->

<!-- live-update:33cba49d9c497d69f0f5afd6c31a70be1325f6b9b3b59bd75100e224ae022bab -->
# NVIDIA

NVIDIA details AI infrastructure, quantum computing, export controls and GPU-cluster validation for teams building AI systems.

## 2026-12-03 — NVIDIA details Kyber Galaxy and AI infrastructure additions

NVIDIA described Kyber Galaxy as a Vera Rubin NVL72 system redesigned with SpaceX for orbital computing. It also announced infrastructure, inference and agent-tooling work.

## 2026-12-03 — NVIDIA CEO testifies on chip-export controls and diversion risk

Jensen Huang told senators that NVIDIA did not sell restricted chips to customers it believed would divert them to China.

## 2026-12-03 — NVIDIA outlines quantum error correction and calibration work

NVIDIA said Groq 3 LPX supports quantum error correction. Atom Computing deployed an agent to automate calibration. The NVIDIA Accelerated Quantum Research Center will host an Infleqtion neutral-atom quantum computer.

## 2026-12-03 — NVIDIA documents pre-hardware AI-factory validation

NVIDIA published a workflow that uses Mokka and DSX Air to test Kubernetes GPU software, topology and fault handling before physical infrastructure arrives.

## 2026-12-03 — NVIDIA CEO acknowledges downstream chip-smuggling risk

Jensen Huang said systems containing NVIDIA chips are being smuggled into China through points farther down the supply chain.

### Usage and practices

- Install Mokka on a CPU-backed local Kubernetes cluster. This exposes a simulated GPU profile to unmodified GPU software. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- Run the device plugin, DRA driver, monitoring and remediation components against the simulated nodes. Inject a GPU fault and verify the expected controller, alert and drain behavior. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- For rack and fabric scenarios, sign in to DSX Air and launch a Mokka plus KWOK marketplace lab. Wait for the topology to become Active before using its node console. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- Store topology and profiles as files. Checkpoint a known-good simulation, then run topology edits and injected-fault checks through CI before hardware delivery. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- Use repeatable file-defined topology and GPU profiles with checkpoints. Every validation run should begin from a known state. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- Test Day 2 changes and fault remediation in simulation. Retain a real-hardware validation phase because simulation is not a replacement for it. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- Treat reported quantum decoder gains as architecture- and decoder-specific evaluation results. Evaluate the LPX approach against the target code and latency budget. [NVIDIA’s quantum-workload guide](https://developer.nvidia.com/blog/run-low-latency-quantum-workloads-on-nvidia-groq-3-lpx/)

### Additional evidence

- 2026-12-03: NVIDIA’s earlier GTC release identifies Kyber Galaxy as a full Vera Rubin NVL72 system redesigned with SpaceX for orbital computing, with a 2027 launch target. It also names the Vera RTX PRO Server, Groq 3 LPX, Cerebras inference collaboration, DSX POD containers and cuPlasma as associated announcements. [NVIDIA’s GTC release](https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/)
- 2026-12-03: The hearing record says Huang stated that NVIDIA had not sold restricted chips to customers it believed would divert them to China. This limits the claim to the company’s customer-screening position and does not prove downstream tracking. [The hearing record](https://www.youtube.com/watch?v=tWgAXlvHMDQ)
- 2026-12-03: A technical description specifies that a Groq 3 LPX rack contains 256 LPUs. NVIDIA positions it for deterministic, low-latency quantum-error-correction decoding and reports comparative decoder results as vendor measurements. [NVIDIA’s quantum-workload guide](https://developer.nvidia.com/blog/run-low-latency-quantum-workloads-on-nvidia-groq-3-lpx/)
- 2026-12-03: No separate public source was found that added verified details beyond the published Mokka and DSX Air validation guide. [NVIDIA’s validation guide](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/)
- 2026-12-03: Huang acknowledged that systems containing NVIDIA chips are being smuggled into China. He attributed diversion to points farther down a complex supply chain rather than NVIDIA’s direct sales. [The hearing record](https://www.youtube.com/watch?v=6ILt0UDr2UY)
- 2026-12-03: NVIDIA states that Groq 3 LPX supports quantum error correction alongside accelerated computing. Atom Computing deployed an agent to automate quantum-processor calibration. The NVIDIA Accelerated Quantum Research Center will host an Infleqtion neutral-atom quantum computer. [NVIDIA’s quantum announcement](https://blogs.nvidia.com/blog/us-quantum-groq-3-lpx-error-correction/)
- 2026-12-03: NVIDIA describes Groq 3 LPX quantum-error-correction work and an Atom Computing agent that automates quantum-processor calibration. [NVIDIA’s quantum announcement](https://blogs.nvidia.com/blog/us-quantum-groq-3-lpx-error-correction/)

### Subsequent developments

- 2026-12-01: NVIDIA published its Groq 3 LPX quantum-error-correction result. It claimed up to 5x higher decoding accuracy, nearly 14x faster performance and more than 20% lower physical-qubit requirements for the evaluated approach. [NVIDIA’s quantum announcement](https://blogs.nvidia.com/blog/us-quantum-groq-3-lpx-error-correction/)

### Limits and open questions

- AI and Accelerated Computing Platform combines company-wide infrastructure releases, a deployment-validation toolchain, quantum research and export-control testimony. No public source defines it as one discrete product.
- The cited quantum accuracy, speed and physical-qubit figures are NVIDIA claims for evaluated decoders and workloads, not general platform guarantees.

<!-- Retained base: 23cd64c3c28f6e6e79991871a50f5ecfb801c169; article blob: 42fb7310c9b00cccbe197b83d6d479ffce9d301a -->

<!-- live-update:bb488825b909707e6dfb2d0c7c842b3398d709635e249a94483b37d4dfa635d6 -->
## 2026-12-04 — NVIDIA faces congressional export-control scrutiny after Huang testimony

Public records identify a Senate export-controls hearing with NVIDIA CEO Jensen Huang. The committee later asked NVIDIA to preserve records on export-control oversight and counterparties.

### Usage and practices

- Pick the deployment setting for the workload: cloud, office, data center or edge. [Source](https://www.nvidia.com/en-us/)
- Match the workload to the platform layer it needs: AI, simulation, digital twins, graphics or data-center computing. [Source](https://www.nvidia.com/en-us/)
- Build and run the application on NVIDIA's full stack: chips, systems, software, libraries and models. [Source](https://www.nvidia.com/content/dam/en-zz/Solutions/about-nvidia/corporate-nvidia-in-brief.pdf#page=2)

### Additional evidence

- 2026-12-04: The testimony took place on December 3, not December 4. It was an open Senate Banking Committee hearing titled “Protecting America’s AI Advantage: Oversight of U.S. Export Controls”, with Jensen Huang listed as the NVIDIA witness. [Source](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls?ftag=MSFd61514f)
- 2026-12-04: Chinese-language reporting calls this Huang's first public congressional hearing. It says he acknowledged that computers containing NVIDIA chips had been smuggled or diverted to China, and blamed downstream supply-chain complexity. [Source](https://www.voachinese.com/a/five-takeaways-jensen-huang-senate-hearing-20261204/8231277.html)

### Subsequent developments

- 2026-12-03: The Senate Banking Committee held its open export-controls oversight hearing, with Huang as the listed witness. The committee later asked NVIDIA to preserve records on export controls, KYC, end-use checks, named counterparties and related oversight matters. [Source](https://www.banking.senate.gov/newsroom/majority/chairman-tim-scott-issues-record-preservation-letter-to-nvidia/)

### Superseded guidance (retained for history)

- 2026-12-03: The earlier event label dated Huang's Capitol Hill testimony to December 4, 2026. [Source](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls?ftag=MSFd61514f)

### Limits and open questions

- The subject label names an AI and accelerated-computing platform. The dated event is about NVIDIA's corporate governance and export-control scrutiny. The evidence does not show these are the same knowledge-base subject, and this may be a company/platform conflation.
- No public primary source checked so far shows a product change for practitioners on the platform on December 4, 2026.
- The searches so far found no qualified practitioner account of using this platform.


<!-- Retained base: 21a6464fe42c378c374e9c898f2a99dc051246b4; article blob: ef18433e28826d73997f89c6a445d20f6179cb67 -->

<!-- live-update:997f7d15b1124e81cb891e40992fd6251415f52fa987c3d9b30428cb5ff77ec2 -->
## 2022-03-28 — EG3D demonstrated NVIDIA research on 3D-aware image generation

The video covered EG3D, a research model that learns 3D-aware image synthesis and geometry from collections of 2D photographs. It did not show an instant, released workflow for rebuilding a specific model from a few photos.

### Usage and practices

- Pick a pretrained EG3D checkpoint for FFHQ, AFHQ or ShapeNet Cars. It is not a general-purpose photo-to-mesh service. [Source](https://catalog.ngc.nvidia.com/orgs/nvidia/research/models/eg3d/-/version-history)
- Load a checkpoint in the included visualizer. Sweep latent codes to change the scene identity, and move the camera to inspect the generated views. [Source](https://github.com/NVlabs/eg3d/blob/main/docs/visualizer_guide.md)
- For custom training, prepare 2D images with camera metadata. Then run the documented training configuration for your domain. [Source](https://github.com/NVlabs/eg3d)
- Give custom data camera intrinsics and extrinsics. A raw folder works directly, but the docs say it may be suboptimal. [Source](https://github.com/NVlabs/eg3d)
- Use an intermediate truncation value if you can accept a modest loss of diversity for more consistent quality. [Source](https://github.com/NVlabs/eg3d/blob/main/docs/visualizer_guide.md)
- Raise depth samples only if less flicker is worth slower, slightly blurrier rendering. [Source](https://github.com/NVlabs/eg3d/blob/main/docs/visualizer_guide.md)

### Additional evidence

- 2022-03-28: The linked video names the work as EG3D, short for Efficient Geometry-aware 3D Generative Adversarial Networks. It covers generative 3D-aware synthesis trained from collections of 2D photographs, with StyleGAN-like latent-space interpolation and editing. It does not establish instant reconstruction of a particular object from several photographs. [Source](https://arxiv.org/abs/2112.07945)

### Subsequent developments

- 2021-12-15: The EG3D preprint described real-time, multi-view-consistent 3D-aware image synthesis and high-quality geometry from collections of 2D photographs. It uses a tri-plane representation. [Source](https://arxiv.org/abs/2112.07945)
- 2022-06-07: NVIDIA made pretrained EG3D models for FFHQ, AFHQ and ShapeNet Cars available through NGC. [Source](https://catalog.ngc.nvidia.com/orgs/nvidia/research/models/eg3d/-/version-history)

### Limits and open questions

- The organization-level name is broader than the identified EG3D research project.
- The event was labelled as multi-photo reconstruction. The identified EG3D paper describes category-level 3D-aware generation trained from 2D image collections. No public source established that the video demonstrated a released reconstruction workflow.
- No current maintenance, support or production-readiness commitment for the EG3D repository was established.


<!-- Retained base: c3f5d71e0bcf56b04b3cdc8a46a1a97db0b27449; article blob: 83b676305e955718c1b6cac12f9460cf02e122ec -->

<!-- live-update:b24cc262247e69c6c30cdbea4a5c065050e0a258d52a3d867697635d6d1b80d0 -->
## 2026-12-11 — NVIDIA regional-cloud leasing plan has undefined public scope

NVIDIA is reported to be moving toward leasing integrated AI systems to regional cloud providers. There is no published launch date and no full definition of a provider. Reporting says leasing may be optional for some operators.

## 2026-12-11 — NVIDIA proposes retained-ownership model for regional cloud systems

NVIDIA said it plans to supply regional cloud providers with integrated systems that it keeps owning for their useful life. The plan combines inspections, GPU location checks, end-user disclosure and required licensing.

### Usage and practices

- Check whether the provider and the deployment fall inside the regional-cloud framework before planning a Vera Rubin deployment. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)
- Use the supplied integrated system under an arrangement where NVIDIA keeps ownership through the system's useful life. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)
- Keep verified GPU identity and location records through Fleet Intelligence, and allow periodic physical inspection. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)
- Disclose end users and get any required U.S. Department of Commerce licenses before giving access. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)
- Keep hardware inventory, site location, end-user and license evidence consistent, so each access decision can be audited. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)
- For non-US neocloud operations, run Fleet Intelligence and keep evidence that suits BIS identity and location audits. Post-shipment verification at customer sites continues. [Source](https://nvidianews.nvidia.com/_gallery/download_pdf/6b0d81c23d63320f9dc6e391/#page=1)
- Check remote access separately from physical shipment, especially when serving covered D:5 entities. [Source](https://www.bis.gov/media/documents/faq-12.1.2026.pdf#page=1)

### Additional evidence

- 2026-12-11: The reported plan did not define "regional cloud provider", set a launch date, or establish that leasing is mandatory for every provider. The apparent focus is overseas neocloud operators, and leasing may be optional for some providers. [Source](https://m.cnbeta.com.tw/view/1590396.htm)
- 2026-12-11: The prepared statement says NVIDIA would supply complete integrated computer systems and keep ownership for their useful life. It also lists periodic physical inspections, Fleet Intelligence to verify GPU identity and location, end-user disclosure, and any needed Commerce licenses. Vera Rubin is already in volume production and would go to regional providers only through this proposed framework. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)

### Subsequent developments

- 2026-11-19: The BIS Remote Access Rule took effect. It extends controls to certain remote access to advanced computing capabilities. Qualifying data centers that serve D:5 entities above the stated compute threshold need authorization or must fall within an exception. [Source](https://www.bis.gov/media/documents/faq-12.1.2026.pdf#page=1)
- 2026-11-30: NVIDIA expanded its export-control program. Non-US neocloud providers must use Fleet Intelligence for BIS audit identity and location verification. NVIDIA said it would keep verifying sites after shipment. [Source](https://nvidianews.nvidia.com/_gallery/download_pdf/6b0d81c23d63320f9dc6e391/#page=1)

### Superseded guidance (retained for history)

- 2026-12-10: For Vera Rubin supplied to regional cloud providers, the earlier assumption that the provider buys and owns the system no longer holds. NVIDIA's stated retained-ownership framework replaces it. [Source](https://punchbowl.news/wp-content/uploads/2026.12.10-Statement-of-Jensen-Huang.pdf#page=2)

### Limits and open questions

- The public materials do not define the full set of regional cloud providers, the final contract terms, pricing or the launch schedule. They also do not say whether every affected provider must lease rather than buy.
- This is a NVIDIA regional-cloud delivery and export-compliance program, not a separately named product.
- The B300 order-redirection figure was not independently verified from a primary public source.


<!-- Retained base: 44445408b63541495b144555fa79189b6523509f; article blob: b681e95e44782c06db2b9fdf7a9b9ed8e733dcf1 -->
