---
name: blender-fluid-modular-cache
title: "Fluid Replay, Modular caches and secondary bakes"
description: "Order the data, liquid mesh and gas noise stages and release only the caches affected by edits."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Fluid", "Modular", "Resumable", "Bake Mesh", "Bake Noise"]
sources:
  - title: "Blender 4.5 · Cache"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/domain/cache.html"
  - title: "Blender 4.5 · Mesh"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/domain/liquid/mesh.html"
  - title: "Blender 4.5 · Noise"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/domain/gas/noise.html"
---

# Fluid Replay, Modular caches and secondary bakes

Liquid meshing and gas noise consume the base simulation. Their controls change the derived result independently of the base grid.

- On the domain open **Physics Properties → Fluid → Cache**. Give each domain its own directory and set the frame range. **Replay** requires sequential playback from the start with **Play Every Frame**.

- Choose **Modular** and enable **Resumable** before the first bake so secondary stages have the required data. Under **Settings** click **Bake Data**.

- For liquids enable **Mesh** and click **Bake Mesh**. Higher **Upres Factor** refines surface reconstruction. A larger **Particle Radius** closes gaps but can merge nearby sheets.

![Modular cache dependencies](./assets/controls.svg)

- For gas enable **Noise** and use **Bake Noise** after data. Raising the noise resolution adds detail to existing motion without resolving missing large-scale flow.

- Use **Free Mesh** or **Free Noise** for secondary changes. Release these before **Free Data** for solver edits. **All → Bake All** runs enabled stages together, with **Free All** for a full rebuild.
