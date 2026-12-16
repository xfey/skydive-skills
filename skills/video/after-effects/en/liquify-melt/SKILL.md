---
name: after-effects-liquify-melt
title: "Liquify masks, mesh tools and distortion strength"
description: "Protect masked pixels, edit the distortion mesh and animate its influence with Distortion Percentage."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Liquify", "Freeze Area Mask", "Warp", "Distortion Percentage"]
sources:
  - title: "Apply Distort effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
---

# Liquify masks, mesh tools and distortion strength

The mesh stores a deformation. **Distortion Percentage** controls how strongly it affects the image, so a single mesh can fade in and out.

1. On the target layer draw a closed mask around the area to protect. Press **M** and set mask mode to **None** to preserve the full image.

2. Apply `Effect > Distort > Liquify`. Under **Freeze Area Mask** select the mask. Use **Mask Opacity 100%** and feather its edge by **3–5 px**.

![Liquify · Frozen center · Warp strokes · 100% distortion](./assets/diagram.svg)

3. In **Effect Controls** enable **View Options > View Mesh**. Select **Warp** to push pixels along the drag direction. Adjust **Brush Size** to the feature width and use low **Brush Pressure** for gradual changes.

4. Use **Reconstruct** over folds where the grid doubles back. Turn off the mesh and leave the distortion mesh itself unkeyed.

5. Key **Distortion Percentage** between **0%** for the source and **100%** for the stored mesh. Reverse the values to undo the deformation over time. Select the keys and press **F9** to ease the transition.
