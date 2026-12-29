---
title: "worker-comfyui on RunPod: Model Not Found on a Network Volume"
description: "Why worker-comfyui on RunPod Serverless does not see a model on a network volume: a doubled /runpod-volume path, a missing models folder, or a diffusion_models folder the worker does not scan. Folder table, debug flag and fixes."
category: troubleshooting
tags: [runpod, serverless, comfyui, worker-comfyui, network-volume, models]
aliases: ["ComfyUI worker model not found", "runpod-volume path"]
---

# worker-comfyui on RunPod: Model Not Found on a Network Volume

The usual cause is a path. The worker looks for models only under `/runpod-volume/models/<folder>/`, and only in the ten folders named in its `extra_model_paths.yaml`. Three mistakes produce the same "not in list" error: `/runpod-volume` repeated inside the volume, files outside `models/`, and files in `models/diffusion_models/` or `models/text_encoders/`, which the worker does not scan on the volume.

Checked on 29 December 2026 against the `main` branch of [worker-comfyui](https://github.com/runpod-workers/worker-comfyui) (latest release 5.11.0; the newest `-base` image on Docker Hub that day was 5.10.0) and ComfyUI `folder_paths.py`. The behavior is read from the source files; it was not reproduced on an endpoint for this article.

## Where a File Has to Be

| Where you look from | Root of the volume | A LoRA lies at |
|---|---|---|
| Serverless worker | `/runpod-volume` | `/runpod-volume/models/loras/a.safetensors` |
| Pod with the same volume | `/workspace` | `/workspace/models/loras/a.safetensors` |
| S3-compatible API | `s3://<VOLUME_ID>` | `s3://<VOLUME_ID>/models/loras/a.safetensors` |

The volume itself never contains a folder called `runpod-volume` or `workspace`. These are mount points.

## Cause 1: The Doubled Path

Files uploaded to `s3://<VOLUME_ID>/runpod-volume/models/...` appear in the worker as `/runpod-volume/runpod-volume/models/...`. An open [pull request to the worker's documentation](https://github.com/runpod-workers/worker-comfyui/pull/193) describes this case.

Check from a Pod that has the volume attached:

```bash
ls /workspace                      # expected: models
find /workspace -maxdepth 4 -name "*.safetensors" | head -20
```

Move the folder one level up:

```bash
mv -n /workspace/runpod-volume/models /workspace/models
```

`mv -n` does not overwrite existing files. If `/workspace/models` already exists, move the subfolders one by one.

## Cause 2: The Folder Is Not Scanned

This is the whole list the worker adds to ComfyUI, from [`src/extra_model_paths.yaml`](https://github.com/runpod-workers/worker-comfyui/blob/main/src/extra_model_paths.yaml):

```yaml
runpod_worker_comfy:
  base_path: /runpod-volume
  checkpoints: models/checkpoints/
  clip: models/clip/
  clip_vision: models/clip_vision/
  configs: models/configs/
  controlnet: models/controlnet/
  embeddings: models/embeddings/
  loras: models/loras/
  upscale_models: models/upscale_models/
  vae: models/vae/
  unet: models/unet/
```

`diffusion_models` and `text_encoders` are absent. Guides for recent models such as FLUX.2, Z-Image, Wan and Qwen Image tell you to use exactly these two folders, so a layout that works on a local ComfyUI fails on the volume.

ComfyUI treats the old and the new names as one category: `folder_paths.py` maps `unet` to `diffusion_models` and `clip` to `text_encoders`. Files in the old folders are therefore offered to the new loader nodes.

| File | Folder on a local ComfyUI | Folder on the volume without changes to the worker |
|---|---|---|
| Diffusion model | `models/diffusion_models/` | `models/unet/` |
| Text encoder | `models/text_encoders/` | `models/clip/` |
| VAE, LoRA, ControlNet | the same | the same |
| Audio encoder, model patch | `models/audio_encoders/`, `models/model_patches/` | no replacement: extend the YAML |

### Fix Without a New Image

```bash
cd /workspace/models
mkdir -p unet clip
mv -n diffusion_models/*.safetensors unet/
mv -n text_encoders/*.safetensors clip/
```

### Fix With Your Own Image

Add the folders to a copy of the file and put it over the original. A [pull request with the same idea](https://github.com/runpod-workers/worker-comfyui/pull/166) has been open since September 2025.

```yaml
runpod_worker_comfy:
  base_path: /runpod-volume
  checkpoints: models/checkpoints/
  clip: models/clip/
  clip_vision: models/clip_vision/
  configs: models/configs/
  controlnet: models/controlnet/
  embeddings: models/embeddings/
  loras: models/loras/
  upscale_models: models/upscale_models/
  vae: models/vae/
  unet: models/unet/
  diffusion_models: models/diffusion_models/
  text_encoders: models/text_encoders/
  audio_encoders: models/audio_encoders/
  model_patches: models/model_patches/
```

```dockerfile
FROM runpod/worker-comfyui:5.10.0-base
COPY extra_model_paths.yaml /comfyui/extra_model_paths.yaml
```

## Turn On the Worker's Own Report

Set `NETWORK_VOLUME_DEBUG=true` in the endpoint's environment variables, let the workers restart and send any request. The log then shows whether the YAML exists, whether the volume is mounted, whether `models/` is there, and which files were found.

Reading it:

- `NOT MOUNTED: /runpod-volume`: the endpoint has no volume. Select it under Advanced, Select Network Volume.
- `NOT FOUND: /runpod-volume/models`: cause 1, or the files lie in the root of the volume.
- A file is on the volume and missing from the report: cause 2, or an extension the worker does not list.

The report covers the same ten folders. It says nothing about files in `diffusion_models/`, so an empty report does not prove that the volume is empty.

Remove the variable afterwards, because the report is printed for every request.

## Order of Checks

1. Compare the file name in the workflow JSON with the file on the volume, including upper and lower case.
2. Attach the volume to a Pod and run the `find` command above.
3. Check the folder against the table in cause 2.
4. Turn on `NETWORK_VOLUME_DEBUG` and send one request.
5. If the file is listed and the node still refuses it, the loader is of another type: a file in `unet/` is not offered to a checkpoint loader.

## Gotchas

- **Issue:** The workflow runs on a Pod and fails on Serverless with the same volume -> **Fix:** The Pod sees `/workspace`, the worker sees `/runpod-volume`. Do not write either prefix into the workflow; use only the file name.
- **Issue:** The image contains the model, and after a volume is attached the endpoint still works, but new files are ignored -> **Fix:** ComfyUI scans both places. The old file comes from the image, so check the new file against cause 2.
- **Issue:** The build fails because the image tag does not exist -> **Fix:** A GitHub release can appear without an image of the same number. Look the tag up on [Docker Hub](https://hub.docker.com/r/runpod/worker-comfyui/tags).
- **Issue:** RunPod's build tests fail on a model that is on the volume -> **Fix:** The test environment does not mount the volume, according to [the same pull request](https://github.com/runpod-workers/worker-comfyui/pull/193). Test with a model inside the image or remove the test that needs the volume.
- **Issue:** Custom nodes copied to the volume do not load -> **Fix:** The volume is for models. The worker's documentation asks to install nodes in the image.

## See Also

- [[runpod-production]]
- [[comfyui-container-build]]
- [[runpod-serverless-stuck-queue-idle-workers]]
- [[runpod-serverless-diagnostic-image]]
- [ComfyUI not working after an update: what to check first](https://diffusion.love/guides/comfyui-not-working-after-update)
