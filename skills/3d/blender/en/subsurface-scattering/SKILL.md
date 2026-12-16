---
name: blender-subsurface-scattering
title: "Subsurface scattering weight, RGB radius and scale"
description: "Separate the diffuse blend from per-channel scattering distances and choose a Cycles scattering method."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Subsurface Scattering", "Principled BSDF", "Random Walk", "Radius"]
sources:
  - title: "Blender 4.5 · Principled BSDF"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · Subsurface Scattering"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/sss.html"
---

# Subsurface scattering weight, RGB radius and scale

Weight controls how much of the diffuse component scatters below the surface. Radius and Scale control how far it travels.

- In **Shader Editor → Principled BSDF → Subsurface** raise **Weight** from **0** toward **1**. Keep Metallic and Transmission at 0 when isolating this component.

- **Radius** components correspond to red, green and blue. Equal values give equal nominal distances. A larger red component spreads red farther into shadow.

- Nominal distance = **Radius × Scale**. With meter units, `(1, 0.5, 0.25) × 0.002` gives **2, 1, 0.5 mm**. Compare to physical thickness and apply object scale consistently.

![Relative scattering distances](./assets/controls.svg)

- In Cycles **Christensen-Burley** approximates scattering. **Random Walk** traces the interior and handles curved thin regions better when the mesh is closed and free of internal faces.

- For an independent closure use **Shift+A → Subsurface Scattering** and connect it to **Material Output → Surface**. Use **Mix Shader** for a separate mask and avoid counting the same diffuse contribution twice.
