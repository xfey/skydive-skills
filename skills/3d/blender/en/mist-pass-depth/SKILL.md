---
name: blender-mist-pass-depth
title: "Mist pass range, falloff and depth compositing"
description: "Map camera distance to a bounded mask and blend a color using a render pass."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Mist Pass", "Depth", "Render Layers", "Compositor"]
sources:
  - title: "Blender 4.5 · Passes"
    url: "https://docs.blender.org/manual/en/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · World Environment"
    url: "https://docs.blender.org/manual/en/4.5/render/lights/world.html"
  - title: "Blender 4.5 · Mix Color Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/color/mix/mix_color.html"
---

# Mist pass range, falloff and depth compositing

Mist provides a filtered 0…1 distance mask. The Z pass gives depth values. Volume Scatter is needed for actual light scattering.

- In **View Layer Properties → Passes → Data** enable **Mist**. Open **World Properties → Mist Pass** for its range controls.

- **Start** is the near boundary. **Depth** is the span. With Start 5 m and Depth 20 m the far boundary is **25 m**.

- With **Linear** falloff the mask is `clamp((distance − Start) / Depth, 0, 1)`. At 15 m it is 0.5. **Quadratic** delays most of the increase toward the far end.

![Linear range with Start 5 m and Depth 20 m](./assets/controls.svg)

- Render with **F12**. In the Compositor use **Shift+A** to add **Mix Color**. Send **Render Layers → Mist** to the factor and Image to the first color. Set the second color to the far tint.

- Connect Mist alone to **Viewer** to inspect clipping. Route the mix to **Composite** in 4.5 or the first image input of **Group Output** in 5.0.
