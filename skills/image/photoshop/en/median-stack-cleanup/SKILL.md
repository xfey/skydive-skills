---
name: photoshop-median-stack-cleanup
title: "Median and Mean stack modes for motion removal and denoising"
description: "Align a burst inside a Smart Object and choose a per-channel statistic for movement or random noise."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Median, Mean, Stack Mode, noise reduction, long exposure]
sources:
  - title: "Create and process image stacks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-process-image-stacks.html"
  - title: "Image stack rendering modes in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/image-stack-rendering-modes.html"
---

# Median and Mean stack modes for motion removal and denoising

Stack modes evaluate aligned, nontransparent samples at each pixel separately for each channel. **Median** rejects outliers. **Mean** averages all contributing values.

1. Load **7–15** fixed-exposure frames via `File > Scripts > Load Files into Stack` as separate layers. Select all and choose `Edit > Auto-Align Layers` with **Auto**.
2. Choose `Layer > Smart Objects > Convert to Smart Object`, then `Layer > Smart Objects > Stack Mode > Median`. A fixed background must be visible in more than half the frames at each location for reliable removal of moving objects.

![One channel · 38 · 40 · 41 · 41 · 220, Median 41, Mean 76](./assets/diagram.svg)

3. Switch to **Mean** for static scenes. With **N** independent exposures, random noise falls to roughly **1/√N** of its original amplitude. Moving features blur into trails.
4. For a lingering ghost, double-click the Smart Object. Before cropping, select all on a clear frame and copy it. In the parent choose `Edit > Paste Special > Paste in Place`. Add a black mask and reveal only the clean patch.

![Stack Mode · Transient objects, Random noise, Persistent overlap](./assets/settings.svg)

![Median stack illustrated before and after](./assets/before-after.png)
