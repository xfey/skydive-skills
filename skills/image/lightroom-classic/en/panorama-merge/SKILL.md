---
name: lightroom-classic-panorama-merge
title: "Panorama and HDR Panorama projection controls"
description: "Panorama Merge projects overlapping frames onto one canvas and provides three ways to handle irregular edges."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Panorama", "HDR Panorama", "Boundary Warp", "Fill Edges"]
sources:
  - title: "Create panoramas and HDR panoramas in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/panorama.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# Panorama and HDR Panorama projection controls

**Control+M** (Windows **Ctrl+M**) opens **Photo > Photo Merge > Panorama** for selected overlapping shots. For brackets choose **Photo > Photo Merge > HDR Panorama**.

1. For HDR, keep each view’s frames consecutive. Every group needs the same count and offset pattern, such as **−2, 0, +2 EV**. Remove any incomplete group or merge it separately.

2. Use **Spherical** for wide or multirow sets, **Cylindrical** to preserve verticals across a wide sweep and **Perspective** for straight lines over a narrower angle.

![Spherical · Cylindrical · Perspective](./assets/controls.svg)

3. **Boundary Warp** (0–100) stretches borders toward the rectangle. Watch edge proportions. **Fill Edges** synthesizes missing margins. **Auto Crop** trims them away.

4. Inspect seams for parallax or moving details. Select **Create Stack** and **Merge**. The resulting panorama DNG can be cropped and tone-mapped in Develop.
