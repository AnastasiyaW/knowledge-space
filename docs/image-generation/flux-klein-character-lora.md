---
title: "FLUX.2 [klein] Character LoRA: Training Settings and Consent"
description: "Character LoRA on FLUX.2 [klein]: the published starting settings (steps, learning rate, resolution, VRAM), which checkpoint to train, and the consent and likeness checks a real person needs."
category: techniques
tags: [lora, identity, consent, provenance, flux, klein, evaluation, privacy]
aliases: ["Klein Character LoRA", "Klein Identity LoRA", "Klein Person LoRA"]
---

# FLUX.2 [klein] Character LoRA: Training Settings and Consent

Train a character LoRA on a **Base** checkpoint of FLUX.2 [klein], not on the distilled one. The vendor's guide starts at 1,500-3,000 steps with a learning rate of 8e-5 to 1e-4, at 512 px for quick iterations and 1024 px or higher for the final run. If the character is a real person, get their permission first.

| Setting | Starting point in the BFL guide |
|---|---|
| Checkpoint | klein 4B Base (Apache 2.0) for quick iterations, klein 9B Base (FLUX Non-Commercial) for quality |
| Steps | 1,500-3,000 for a character, 1,500-2,500 for a style |
| Learning rate | 8e-5 to 1e-4 for a LoRA |
| Resolution | 512 px first, 1024 px or higher for the final training |
| Captions | descriptive, everything except the concept you teach, with the same trigger word every time |
| GPU and RAM | 4B: 12 GB VRAM, 32 GB RAM; 9B: 22 GB VRAM, 64 GB RAM |
| Trainers | AI-Toolkit, Diffusers |

Source: the [klein training guide](https://docs.bfl.ai/flux_2/flux2_klein_training), read on 2026-12-22. It gives no number of images and no rank, so measure those on your own holdout set.

An identity or character LoRA is not an ordinary style preset. It is a
sensitive adapter that can make a person appear in new contexts. Train or use
one only for an authorized purpose with a clear withdrawal/deletion path and
with review that distinguishes a visual resemblance from verified identity.

## Establish authority before data preparation

Record:

- the depicted person's authorization, allowed purpose, duration, disclosure,
  and revocation contact;
- source-image ownership, acquisition context, and permitted derivative uses;
- retention/deletion policy for originals, captions, crops, masks, adapters,
  checkpoints, previews, and provider copies;
- whether any input leaves the approved environment and the provider's
  applicable data/retention terms; and
- prohibited uses, including identification, authentication, impersonation,
  sensitive-trait inference, or publication without the agreed review.

Do not build an identity dataset from scraped portraits, unverifiable
references, or image embeddings that lack this authority. A trigger word,
caption, face crop, or generated example is not consent.

## Pin model and adapter compatibility

Bind the exact Base checkpoint, runtime, text/image components, adapter
method/configuration, target modules, trainer versions, and inference loader.
BFL's [klein training guide](https://docs.bfl.ai/flux_2/flux2_klein_training)
describes Base variants as fine-tuning starting points, but it does not make a
generic optimizer, image count, rank, caption placement, or “identity”
adapter compatible across every tool and release.

Preserve both adapter weights and configuration. The
[PEFT checkpoint format](https://huggingface.co/docs/peft/developer_guides/checkpoint)
is one example of why a configuration is needed alongside weights. Test the
exact training/inference pair with a non-sensitive approved baseline before
accepting any personal-data run.

## Build an honest evaluation set

Separate training, tuning, and holdout material by original capture, session,
pose/framing, clothing/background, and derivative chain. The evaluation
policy should name what must remain intact and what may change:

- requested context/style/edit;
- likeness judged by authorized reviewers under the stated purpose;
- protected facial/body features, age cues, marks, text, accessories, and
  other regions; and
- failures such as unintended resemblance, sexualization, demeaning context,
  false association, or loss of factual product/background detail.

Do not use an automated similarity score as identification or as the sole
release decision. Do not claim that a generated image proves who a person is,
what they did, or their consent to the output.

## Release and revocation

Keep every approved output traceable to its base, adapter, input policy, and
review receipt. Label AI modification where policy or law requires it. If
authorization expires or is withdrawn, disable new inference, remove the
adapter and derived data according to the agreed deletion policy, and record
the completion without exposing personal material.

If the project cannot meet these controls, do not train an identity adapter;
use a non-identifying character/style workflow or keep the request blocked.

## Related pages

- [[diffusion-lora-training]]
- [[lora-fine-tuning-for-editing-models]]
- [[style-reference-ux]]
- [[flux-klein-9b-architecture]]
