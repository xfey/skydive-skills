---
name: blender-procedural-edge-wear
title: "Break up painted edges with Cycles Pointiness"
description: "Combine a convex-edge mask and noise to reveal bare metal through paint on a beveled part."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Break up painted edges with Cycles Pointiness

Pointiness estimates curvature per vertex. A rounded edge with several segments gives the mask room to vary.

1. Choose **Cycles** and Rendered shading. In the Shader Editor use **Shift+A** to add **Geometry** and **Color Ramp**. Connect **Pointiness → Fac**.
2. Preview the ramp through an **Emission** shader into **Material Output · Surface**. Move black to **0.50** and white toward **0.56**. Slide the stops until only convex rims light up.
3. Feed **Texture Coordinate · Object** into a **Noise Texture**. With applied scale on a 1 m prop, try **Scale 45**, **Detail 3**. Pass its Fac through another ramp at **0.43 / 0.58**.

![Two masks · Multiply · A · Multiply · B · Surface](./assets/setup-net.svg)

4. Multiply the two ramp outputs with **Math → Multiply**. Connect the result to the factor of **Mix Shader**.
5. Connect a painted **Principled BSDF** (Metallic **0**, Roughness **0.42**) first and bare metal (**1**, **0.25**) second. Replace the preview shader with the mix.
6. For fewer chips move the noise ramp’s black stop right. If entire faces glow in the curvature preview, tighten the first ramp after finalizing the mesh density.

![Edge mask · Curvature alone · Curvature × noise](./assets/result-wear.svg)
