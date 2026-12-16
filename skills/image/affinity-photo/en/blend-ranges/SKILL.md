---
name: affinity-photo-blend-ranges
title: "Blend Ranges and edge coverage"
description: "Control layer visibility using source or underlying tones and control antialiasing separately with Coverage Map."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Blend Ranges", "Blend Options", "Source Layer Ranges", "Underlying Composition Ranges", "Coverage Map"]
sources:
  - title: "Affinity Photo 2 · Layer blend ranges"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Photo 2 · Layers panel (Photo Persona)"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/layersPanel.html"
---

# Blend Ranges and edge coverage

Control layer visibility using source or underlying tones and control antialiasing separately with Coverage Map.

1. Select a layer and open **Layers > Blend Options** with the cog. In **Blend Ranges**, choose the composite or one channel. **In** runs dark to light. **Out** sets visibility at that input.

2. In **Source Layer Ranges**, lower the left node to fade dark source pixels. Add a node near the top to anchor the tones that should stay opaque.

![Blend Ranges and edge coverage · Source Layer Ranges · Underlying Composition Ranges · Coverage Map](./assets/controls.svg)

3. In **Underlying Composition Ranges**, lower the right node to let bright areas beneath show through. Drag horizontally to set the transition width. Disable **Linear** for curved ramps.

4. **Coverage Map** remaps partially covered edge pixels. A flat line at the top removes antialiasing. In RGB, **Blend Gamma** changes midtone blending, with 1.0 for linear RGB and 2.2 for conventional sRGB blending.
