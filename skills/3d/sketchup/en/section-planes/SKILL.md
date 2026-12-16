---
name: sketchup-section-planes
title: "Section planes and nested active cuts"
description: "Control cut direction, visibility and the scope of simultaneous sections."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Section Plane", "Active Cut", "Align View", "Reverse"]
sources:
  - title: "SketchUp · Creating and Using Section Planes"
    url: "https://help.sketchup.com/en/sketchup/slicing-model-peer-inside"
  - title: "SketchUp · Creating Scenes"
    url: "https://help.sketchup.com/en/sketchup/creating-scenes"
  - title: "SketchUp · Customizing Modeling Settings to Complement a Style"
    url: "https://help.sketchup.com/en/sketchup/customizing-modeling-settings-complement-style"
---

# Section planes and nested active cuts

**Tools → Section Plane** places a cutting plane in the open context. Close all groups for a model-wide cut or open one group to section only its contents.

- Hover over a face and hold **Shift** to keep its orientation. **↑** sets a blue normal for a horizontal slice, **→** red and **←** green for vertical cuts. Click to place and name it.

- Select the plane with **Move** (`M`) and enter a distance along its normal. Right-click → **Reverse** swaps the retained side. **Align View** looks perpendicular to the cut.

![Parent  ·  full cut · Nested  ·  local second cut](./assets/controls.svg)

- Double-click a plane or right-click → **Active Cut**. Only one cut is active per editing context. A parent cut and a second cut inside a nested group can operate together.

- **View → Section Planes** toggles the plane graphics and handles. **View → Section Cuts** toggles the cutting effect. Hide planes while keeping cuts enabled for presentation.

- Save **Active Section Planes** in a scene to recall the active planes. Save **Style and Fog** too when cut display or fill should follow the scene.
