---
name: after-effects-mask-write-on
title: "Stroke effect — mask order and source reveals"
description: "Sequence mask strokes and choose whether the brush paints pixels or reveals source alpha."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Stroke", "paint style", "Reveal Original Image", "mask path"]
sources:
  - title: "Generate effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
  - title: "Managing and animating shape paths and masks"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
---

# Stroke effect — mask order and source reveals

Stroke follows one or more masks. **Paint Style** determines whether it overlays the source, draws on transparency or reveals existing pixels.

1. Select the layer and draw a mask with **Pen Tool (G)**. The first vertex and path direction determine where the stroke starts and how it advances. Use separate open masks for disconnected segments.

2. Press **M**, arrange the masks in playback order and set their modes to **None**. Apply `Effect > Generate > Stroke`. Select a single mask under **Path** or enable **All Masks**.

![Stroke • Reveal Original Image · End 0% · End 50% · End 100%](./assets/diagram.svg)

3. Enable **Stroke Sequentially** for successive masks or disable it for parallel strokes. Use **On Original Image** to judge coverage. **Brush Size** controls width and **Brush Hardness** controls edge softness.

4. Choose **Paint Style > Reveal Original Image** to expose source pixels along the path, or **On Transparent** to output only the stroke. Key **End** from **0% to 100%** to extend the painted region.

5. Offset **Start** keys relative to **End** for a moving segment. Reduce **Spacing** if dots appear along tight curves. Use separate effect instances for paths that require different widths or timing.
