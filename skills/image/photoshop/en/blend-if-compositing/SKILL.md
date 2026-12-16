---
name: photoshop-blend-if-compositing
title: "Blend If channel thresholds and split sliders"
description: "Control layer visibility by tone or color channel with the This Layer and Underlying Layer sliders."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Blend If, Blending Options, texture, compositing, split sliders]
sources:
  - title: "Use advanced blending options in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "Working with Layer Blend If Sliders in Adobe Photoshop - Retouching Academy"
    url: "https://retouchingacademy.com/working-with-layer-blend-if-sliders-in-adobe-photoshop/"
---

# Blend If channel thresholds and split sliders

Blend If limits visibility without changing pixels. **This Layer** tests the active layer. **Underlying Layer** tests the composite below it.

1. Double-click beside the layer name or choose `Layer > Layer Style > Blending Options`. Under **Blend If**, select **Gray** for brightness or **Red**, **Green** or **Blue** to test a single RGB channel.
2. On **This Layer**, drag black right to hide shadows or white left to hide highlights. The scale runs from **0** to **255**.
3. Hold **Option** (Windows **Alt**) and drag half a handle to split it. A white split at **190 / 240** fades the layer from 190 to 240 and hides brighter values.

![This Layer visibility fades from 190 to 240](./assets/paper.svg)

4. On **Underlying Layer**, split black to **20 / 65** and white to **185 / 235**. Values below 20 or above 235 in the composite show through the active layer.
5. From **65 to 185** this slider leaves the active layer unaffected. Widen either split to soften a visible contour. To reconnect a pair, drag one half back onto the other.

![Underlying Layer split at 20 and 65 for shadows, 185 and 235 for highlights](./assets/surface.svg)
