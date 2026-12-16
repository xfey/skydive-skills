---
name: after-effects-variable-mask-feather
title: "Mask Path animation and variable feather controls"
description: "Transform a closed mask, refine individual vertices and vary edge softness with feather handles."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Mask Feather Tool", "rotoscoping", "Mask Path", "variable feather"]
sources:
  - title: "Use alpha channels, masks, and mattes in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-transparency-and-compositing/work-with-alpha-channels-and-masks/alpha-channels-masks-mattes.html"
  - title: "Managing and animating shape paths and masks"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
  - title: "School of Motion • How to Use Masks in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-masks-in-after-effects"
---

# Mask Path animation and variable feather controls

Uniform **Mask Feather (F)** affects the whole contour. Variable feather handles define independent inner and outer falloff boundaries on closed masks.

1. Choose a clear frame. Draw a closed mask on the footage with **Pen Tool (G)**, following the middle of the soft contour. Use few vertices at stable landmarks.

2. Press **M** and enable **Mask Path** animation. At each change in direction double-click a vertex with **Selection Tool (V)** to transform the whole path. Press **Return** (Windows **Enter**) before correcting individual points.

![Feather handles · Narrow feather · Uniform feather · Variable feather](./assets/diagram.svg)

3. Correct drift between keys, keeping vertex order stable. Under `Layer > Mask > Feather Falloff` choose **Smooth** for gradual transitions or **Linear** for an even ramp.

4. Hold the Pen icon and choose **Mask Feather Tool**. Drag outward from a soft section for a wide falloff. Place shorter handles on both sides of a sharp section. At 1080p try **1–2 px** on sharp edges and **8–20 px** on soft edges.

5. With the feather tool active, use **Left/Right Arrow** to move a point along the path and **Up/Down Arrow** to change width. **Option-drag** a handle (Windows **Alt-drag**) to adjust tension. Feather points animate with **Mask Path**.
