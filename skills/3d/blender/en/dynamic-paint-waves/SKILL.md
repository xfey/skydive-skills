---
name: blender-dynamic-paint-waves
title: "Generate a moving wake with Dynamic Paint"
description: "Use a moving brush to excite vertex waves, open the boundary and cache a reusable water surface."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Dynamic Paint", "Waves", "Canvas", "Brush", "wake"]
sources:
  - title: "Blender 4.5 · Brush"
    url: "https://docs.blender.org/manual/en/4.5/physics/dynamic_paint/brush.html"
  - title: "Blender 4.5 · Canvas"
    url: "https://docs.blender.org/manual/en/4.5/physics/dynamic_paint/canvas.html"
  - title: "CG Cookie · Dynamic Paint tutorial"
    url: "https://www.youtube.com/watch?v=r7EUokATIl0"
---

# Generate a moving wake with Dynamic Paint

Wave detail depends on vertex spacing. Start with a 4 m square grid of 201 × 201 vertices and a brush 30 cm across.

1. Apply scale and orient the grid normals upward. On the grid choose `Physics → Dynamic Paint → Canvas → Add Canvas`.
2. Use **Format → Vertex**, frames **1–100**, then **Surface Type → Waves**. Enable **Open Borders** for ripples that leave the grid.
3. On a sphere choose **Dynamic Paint → Brush → Add Brush**. Use **Mesh Volume** as the source. Lower the sphere until its bottom crosses the surface by about **4 cm**.

![Brush depth · No intersection · 4 cm immersion](./assets/setup-waves.svg)

4. Under **Brush → Waves** choose **Depth Change**. Key sphere Location with **I** over the property at **X −1 m** on frame 1 and **X +1 m** on frame 65.
5. Play from frame 1. For a raised wake try **Factor −0.5**. If spikes form, reduce immersion or limit the brush with **Clamp Waves**. Increase canvas damping for a shorter trail.
6. In the grid’s `Dynamic Paint → Cache` click **Bake**. The last 35 frames allow the waves to decay after the sphere stops.

![Boundary response · Closed · reflection · Open · outgoing](./assets/result-wake.svg)
