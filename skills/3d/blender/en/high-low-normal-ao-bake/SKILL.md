---
name: blender-high-low-normal-ao-bake
title: "Cycles Selected to Active baking, cage projection and image targets"
description: "Choose active image targets, fit a projection cage and save separate normal and occlusion textures in Cycles."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["baking", "Selected to Active", "cage", "normal map", "ambient occlusion"]
sources:
  - title: "Blender 4.5 · Render Baking"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/baking.html"
  - title: "Blender 4.5 · Normal Map Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/vector/normal_map.html"
  - title: "Blender 5.0 · Render Baking"
    url: "https://docs.blender.org/manual/en/5.0/render/cycles/baking.html"
---

# Cycles Selected to Active baking, cage projection and image targets

Align the meshes in world space. Use the final low-poly smoothing, triangulation and a non-overlapping UV map for the bake.

- Choose **Cycles**. In every low-poly material add an unconnected **Image Texture**. Create one shared **2048²** image named **N_low**, set **Non-Color**, and leave that node active in each material.

- In Object Mode select the high-poly sources first and Shift-select the low mesh last. In `Render → Bake` set **Normal**, **Tangent**, **Selected to Active** and image texture output.

- Enable **Cage**. For relief protruding 2 mm try **Cage Extrusion 0.003 m**. For tight gaps duplicate the low mesh, expand it with **Option+S** (Windows **Alt+S**) in Edit Mode and use it as **Cage Object** with identical topology and face order.

![Inward rays · Peaks outside cage · Cage encloses relief](./assets/setup-cage.svg)

- After editing a custom cage, reselect the high meshes and then the low mesh, leaving the cage unselected. Set **Margin → Size 8 px** with enough UV padding. Click **Bake** and save **N_low** via `Image → Save As` in the Image Editor.

- Switch every active target node to a new **AO_low** image, **Non-Color**. Hide unrelated geometry from rendering so it cannot occlude the part. Choose **Ambient Occlusion**, keep the selection order, bake and save separately.

- Reconnect **N_low → Normal Map → Principled BSDF · Normal** on the low mesh. Black misses call for more local cage clearance. Stray adjacent details call for a tighter cage or isolated parts.

![Separate bake targets · N_low · AO_low · BSDF · Normal](./assets/result-net.svg)
