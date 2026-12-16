---
name: unreal-engine-water-bodies
title: "Water Body splines and Landscape carving"
description: "Control shore shape, river depth and surface coverage independently."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Water Body", "Water Zone", "Affects Landscape"]
sources:
  - title: "Epic Games · Water Body Actors in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/water-body-actors-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Landscape Edit Layers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# Water Body splines and Landscape carving

**Edit → Plugins → Water → restart → Place Actors → search Water Body**

Control shore shape, river depth and surface coverage independently.

- Place **Water Body Lake** for a closed outline, River for a varying path or Ocean for surrounding water. Water Zone manages generated surface coverage.

- Select spline points to move them and drag tangent handles to adjust curvature. Add points from the segment context menu for tighter bends.

- On river points adjust **River Width**, **Depth** and **Velocity**. Velocity affects flow direction and speed along the spline.

![Spline / Shore · Depth / Carve · Zone / Coverage](./assets/controls.svg)

- Enable Landscape Edit Layers and **Affects Landscape** for terrain carving. Adjust water heightmap blending and falloff to shape the bank.

- If a spline extends past visible water, inspect **Water Zone → Zone Extent**. The water material shades the surface while underwater post processing controls submerged views.
