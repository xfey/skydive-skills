---
name: photoshop-camera-raw-detail
title: "Camera Raw Detail controls for Denoise and Super Resolution"
description: "Compare noise reduction at native resolution with 2× linear enlargement and verify the output dimensions."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Camera Raw, Denoise, Super Resolution, raw, upscale]
sources:
  - title: "Use Raw Details and Super Resolution in Adobe Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/edit-and-enhance-images/sharpening-and-noise/enhance.html"
  - title: "Open, process, and save images in Adobe Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "Image size, resolution, and resampling in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/image-size-resolution-and-resampling.html"
---

# Camera Raw Detail controls for Denoise and Super Resolution

Open the camera file through `File > Open`. Super Resolution is available in the Camera Raw opening dialog and unavailable in `Filter > Camera Raw Filter`.

1. Open **Edit > Detail** in Camera Raw. Zoom to **100%** and compare noise in smooth areas with texture in fine detail.
2. On a supported raw file, enable **Denoise**. Start near **Amount 35** and lower it if fine detail merges. Judge sharpening after noise reduction.
3. For enlargement, enable **Super Resolution** on the original. Width and height each double, giving **4×** the pixels. Super Resolution cannot be reapplied to the enhanced image.

![Detail comparison · Noisy sample, Denoised, Double width](./assets/diagram.svg)

4. In older Camera Raw builds right-click the filmstrip thumbnail and choose **Enhance**. Apply the selected operation and continue on the enhanced DNG.
5. Open the result in Photoshop. Press **Option+Cmd+I** (Windows **Alt+Ctrl+I**) for **Image Size** and read the dimensions with **Resample** off to avoid a second interpolation.

![Super Resolution · Width, Height, Pixel count](./assets/settings.svg)
