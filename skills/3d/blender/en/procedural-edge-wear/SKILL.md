---
name: blender-procedural-edge-wear
title: "Cycles Pointiness, ramp thresholds and noise masks"
description: "Use convexity and noise as independent factors for procedural shader mixing."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cycles", "Pointiness", "edge wear", "Color Ramp", "Noise Texture"]
sources:
  - title: "Blender 4.5 · Geometry Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/input/geometry.html"
  - title: "Blender 4.5 · Noise Texture Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/textures/noise.html"
  - title: "Blender 4.5 · Principled BSDF"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# Cycles Pointiness, ramp thresholds and noise masks

Pointiness estimates curvature per vertex. A rounded edge with several segments gives the mask room to vary.

- Choose **Cycles** and Rendered shading. In the Shader Editor use **Shift+A** to add **Geometry** and **Color Ramp**. Connect **Pointiness → Fac**.

- Preview the ramp through an **Emission** shader into **Material Output · Surface**. Move black to **0.50** and white toward **0.56**. Slide the stops until only convex rims light up.

- Feed **Texture Coordinate → Object** into **Noise Texture**. Try **Scale 45**, **Detail 3** at unit scale. Pass Fac through another ramp at **0.43 / 0.58**.

![Two masks · Multiply · A · Multiply · B · Surface](./assets/setup-net.svg)

- Multiply the two ramp outputs with **Math → Multiply**. Connect the result to the factor of **Mix Shader**.

- Connect two BSDFs and route the mix to Surface. Factor **0** uses the first shader, **1** uses the second. Reverse the curvature ramp to target concavities.

- Move the noise ramp’s black stop right to reduce coverage. Recalibrate curvature thresholds after changing subdivision levels.

![Combined mask · Curvature alone · Curvature × noise](./assets/result-wear.svg)
