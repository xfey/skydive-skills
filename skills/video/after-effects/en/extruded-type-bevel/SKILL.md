---
name: after-effects-extruded-type-bevel
title: "Text and shape extrusion in Advanced 3D and Cinema 4D"
description: "Set extrusion depth, bevel profile and hole bevel depth on editable 3D layers."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Advanced 3D", "Cinema 4D", "Geometry Options", "extrusion"]
sources:
  - title: "Extrude text and shape layers in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/extruding-text-and-shape-layers/extruding-text-shapes.html"
  - title: "Create 3D text and logos with CINEMA 4D Composition Renderer"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/cinema-4d-compositions/cinema-4d-composition-renderer.html"
---

# Text and shape extrusion in Advanced 3D and Cinema 4D

**Geometry Options** adds depth to live text and shape outlines. Classic 3D renders these layers as flat planes.

1. Enable **3D Layer** on a text or shape layer. Press **Cmd+K** (Windows **Ctrl+K**) for **Composition Settings**. Choose **Advanced 3D** or **Cinema 4D** under **3D Renderer**.

2. Open **Geometry Options**. Set **Extrusion Depth 45**. Press **R** and set **Y Rotation −25°** to expose one side.

![Geometry · Flat · Depth 45 px · Bevel 2 px](./assets/diagram.svg)

3. **Bevel Style** controls edge profile. Start with **Convex** and **Bevel Depth 1–3 px**. For text, lower **Hole Bevel Depth** to preserve narrow interior spaces.

4. Add a **Point** light via `Layer > New > Light` and place it above and to one side at negative Z. Turn off **Draft 3D** to inspect edge shading.

5. For a glow over the finished geometry, nest the entire lit scene in a second comp. Leave **Collapse Transformations** off there and apply **Glow** to the rendered precomp.
