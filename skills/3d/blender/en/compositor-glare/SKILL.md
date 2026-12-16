---
name: blender-compositor-glare
title: "Compositor Glare threshold, spread and isolated outputs"
description: "Separate highlight extraction from glare intensity and choose between Bloom, Fog Glow and Streaks."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Glare", "Bloom", "Fog Glow", "Streaks"]
sources:
  - title: "Blender 4.5 · Glare Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/filter/glare.html"
  - title: "Blender 5.0 · Glare Node"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/filter/glare.html"
  - title: "Blender 5.0 · Group Output"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/output/group_output.html"
---

# Compositor Glare threshold, spread and isolated outputs

The node extracts highlights from its input before generating the effect. A display exposure change leaves these input values unchanged.

- Render with **F12**. In the Compositor enable **Use Nodes** in 4.5 or choose **New** in 5.0. Use **Shift+A → Glare** and connect **Render Layers → Image**.

- Connect **Highlights** to **Viewer**. Start at **Threshold 1** for a scene-linear render. Raise it to isolate brighter sources and increase **Smoothness** for a softer transition.

- **Bloom** spreads highlights efficiently. **Fog Glow** produces a softer halo. Adjust **Size** for spread and **Strength** for intensity. **Streaks** uses a count and angle for directional rays.

![Highlight extraction and spread](./assets/controls.svg)

- **Image** includes the original plus glare. **Glare** contains only the effect. Use the latter for independent tinting before adding it to the original once.

- Set **Quality → High** for full-resolution processing. Send the combined image to **Composite** in 4.5 or the active **Group Output** in 5.0.
