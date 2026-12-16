---
name: blender-dynamic-paint-waves
title: "Dynamic Paint wave sources, damping and open borders"
description: "Couple brush intersection depth to vertex displacement and control wave propagation at the canvas edge."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Dynamic Paint", "Waves", "Canvas", "Brush", "Damping"]
sources:
  - title: "Blender 4.5 · Brush"
    url: "https://docs.blender.org/manual/en/4.5/physics/dynamic_paint/brush.html"
  - title: "Blender 4.5 · Canvas"
    url: "https://docs.blender.org/manual/en/4.5/physics/dynamic_paint/canvas.html"
  - title: "CG Cookie · Dynamic Paint tutorial"
    url: "https://www.youtube.com/watch?v=r7EUokATIl0"
---

# Dynamic Paint wave sources, damping and open borders

Waves displace canvas vertices. Use several vertices across the brush footprint to resolve the disturbance.

- Apply scale and orient the grid normals upward. On the grid choose `Physics → Dynamic Paint → Canvas → Add Canvas`.

- Use **Format → Vertex**, set the frame range, then **Surface Type → Waves**. Enable **Open Borders** for ripples that leave the grid.

- On the source mesh choose **Dynamic Paint → Brush → Add Brush**. With **Mesh Volume**, only canvas vertices inside the closed volume contribute.

![Brush depth · No intersection · 4 cm immersion](./assets/setup-waves.svg)

- In **Brush → Waves** choose **Depth Change** for a response to changing intersection depth. Animate the brush by hovering Location and pressing **I** at different frames.

- Play from the first frame. Negative **Factor** reverses the displacement direction. If spikes form, reduce immersion or limit the brush with **Clamp Waves**. Increase canvas damping for a shorter trail.

- Set the end frame beyond the last brush movement for decay. In the canvas **Dynamic Paint → Cache** click **Bake**.

![Boundary response · Closed · reflection · Open · outgoing](./assets/result-wake.svg)
