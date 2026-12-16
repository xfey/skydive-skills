---
name: blender-glass-transmission
title: "Glass BSDF, transmission and refraction limits"
description: "Set interface reflection, roughness and optical depth, then choose the tracing controls for Cycles or EEVEE."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Glass BSDF", "Transmission", "IOR", "Raytracing"]
sources:
  - title: "Blender 4.5 · Glass BSDF"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/glass.html"
  - title: "Blender 4.5 · Principled BSDF"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · Materials"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/material_settings.html"
  - title: "Blender 4.5 · Light Paths"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/render_settings/light_paths.html"
---

# Glass BSDF, transmission and refraction limits

Glass combines reflection and refraction. Alpha controls coverage and cannot set a refracted direction.

- In the Shader Editor use **Shift+A → Glass BSDF** and connect it to **Material Output → Surface**. For layered materials use **Principled BSDF → Transmission → Weight 1** with **Metallic 0**.

- Use white for neutral transmission. At **IOR 1.5** the reflection at normal incidence from air is about **4%**. Increase **Roughness** from 0 toward 0.2 to blur transmitted detail.

- For a closed solid use **Shift+N** in Edit Mode to orient faces outward. Connect **Volume Absorption** to **Volume** for tint that deepens with path length.

![Two interfaces through a closed shell](./assets/controls.svg)

- In **Cycles → Light Paths → Max Bounces** allow two transmission events per simple closed shell. Both **Transmission** and **Total** must accommodate the complete path.

- In EEVEE enable **Render Properties → Raytracing**. Under **Material → Settings → Surface** use **Dithered** and **Raytraced Transmission**. Screen traces fall back to probes outside visible depth.
