---
name: affinity-photo-frequency-separation
title: "Frequency Separation methods and retouch layers"
description: "Split texture from tone using Gaussian, Median or Bilateral filtering and edit each band independently."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Frequency Separation", "Bilateral", "Gaussian", "Low Frequency", "High Frequency", "Combined"]
sources:
  - title: "Affinity Photo 2 · Frequency separation"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Retouching/retouch_frequencySeparation.html"
  - title: "Affinity Photo 2 · Bilateral Blur"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_bilateralBlur.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Frequency Separation methods and retouch layers

Split texture from tone using Gaussian, Median or Bilateral filtering and edit each band independently.

1. Run **Filters > Frequency Separation** on a pixel layer. Drag in either preview to set **Radius**. Stop when the low-frequency side loses fine texture but retains the main boundaries.

2. For **Method**, **Gaussian** gives weighted smoothing. **Median** preserves edges more strongly. **Bilateral** protects high contrast, with higher **Tolerance** allowing more dissimilar neighbors to blend.

![Frequency Separation methods and retouch layers · Low Frequency · High Frequency · Combined](./assets/controls.svg)

3. Apply and select **Low Frequency** in **Layers**. Use a blur or healing brush to even broad tone and color. Keep strokes within a tonal boundary to avoid bleeding.

4. Press **F** to switch to **High Frequency**. Sample the current layer with the Clone Brush for texture corrections. Keep its **Linear Light** blend mode to recombine both bands. **F** switches back.
