---
name: blender-shader-displacement
title: "Cycles displacement midlevel, scale and bump detail"
description: "Interpret height maps as signed offsets and choose which frequencies affect the silhouette."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Displacement", "Bump", "Cycles", "Midlevel"]
sources:
  - title: "Blender 4.5 · Displacement Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/vector/displacement.html"
  - title: "Blender 4.5 · Displacement"
    url: "https://docs.blender.org/manual/en/4.5/render/materials/components/displacement.html"
  - title: "Blender 4.5 · Material Settings"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/material_settings.html"
---

# Cycles displacement midlevel, scale and bump detail

Bump modifies shading normals. True displacement moves sampled surface points and changes the silhouette.

- Select **Cycles**. In the Shader Editor use **Shift+A** to add **Image Texture** and **Displacement**. Set the height image to **Non-Color** and connect Color to Height.

- Connect **Displacement → Material Output → Displacement**. Keep the BSDF on Surface. Prefer 16-bit or float height data to reduce visible steps.

- Offset = `(Height − Midlevel) × Scale`. At **Midlevel 0.5** and **Scale 0.02** a 0…1 map spans −0.01…+0.01 units. Set Midlevel to 0 for positive-only height.

![Offset from a 0.5 midlevel](./assets/controls.svg)

- Under **Material Properties → Settings → Surface → Displacement** choose **Bump Only**, **Displacement Only** or **Displacement and Bump**. The combined mode supplements coarse geometry with fine shading.

- Add **Subdivision Surface** for sufficient samples before rendering. Use **Simple** subdivision to preserve planar edges. Increasing image resolution alone cannot refine a sparse silhouette.
