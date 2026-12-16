---
name: photoshop-star-trails-lighten
title: "Star trails with Lighten and Maximum stack mode"
description: "Blend a sequence with Lighten, mask out stray light and retain the foreground from one clean frame."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [star trails, Lighten, night photography, stacking]
sources:
  - title: "Blending mode descriptions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "Create and process image stacks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-process-image-stacks.html"
  - title: "Image stack rendering modes in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/image-stack-rendering-modes.html"
---

# Star trails with Lighten and Maximum stack mode

Use a tripod sequence with minimal gaps and identical white balance. Leave the stars free to move across the frame.

1. Choose `File > Scripts > Load Files into Stack`. Leave automatic alignment and Smart Object creation off. Keep one clean foreground exposure at the bottom.
2. Select all sky layers above that base. Set **Lighten** in **Layers**. At full opacity each output channel takes **max(base, blend)**, accumulating the brightest samples across frames.
3. Group those layers with **Cmd+G** (Windows **Ctrl+G**). Set the group to **Lighten** as well. Add a white mask to the group and paint black below the horizon to show only the clean foreground.

![Sky sequence · One frame, Lighten, Masked horizon](./assets/diagram.svg)

4. Toggle individual frames to locate a stray plane trail. Add a mask to that frame and paint black just over the streak. Keeping the rest of the frame prevents gaps across the entire sky.
5. For a clean sequence, converting just the sky layers to one Smart Object and choosing `Layer > Smart Objects > Stack Mode > Maximum` also keeps the brightest channel samples.

![Exposure stack · Sky frames, Group mask, Base exposure](./assets/settings.svg)
