---
name: sketchup-entity-statistics
title: "Entity Info, model statistics and cleanup"
description: "Read geometry properties and distinguish unused definitions from geometry that needs repair."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Entity Info", "Statistics", "Purge Unused", "Fix Problems"]
sources:
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/en/sketchup/inspecting-entity"
  - title: "SketchUp · Improving Performance"
    url: "https://help.sketchup.com/en/sketchup/improving-performance"
  - title: "SketchUp · Purging Unused Entities"
    url: "https://help.sketchup.com/en/3d-warehouse/purging-unused-entities"
  - title: "SketchUp · Drawing Basic Shapes"
    url: "https://help.sketchup.com/en/sketchup/drawing-basic-shapes"
---

# Entity Info, model statistics and cleanup

Right-click → **Entity Info** or open **Window → Entity Info** (Windows **Window → Default Tray → Entity Info**). Fields follow the selection type. Mixed selections show fewer shared fields.

- Select faces for combined **Area**, an edge for **Length** or an intact arc for **Radius** and **Segments**. Click the rim of a circle to access curve properties instead of its face area.

- A **Solid Group** or **Solid Component** reports **Volume**. Expand details for tag, instance name and available **Hidden**, **Locked**, **Cast Shadows** and **Receive Shadows** controls.

![Entity Info  ·  one solid · Purge  ·  unused definition](./assets/controls.svg)

- **Window → Model Info → Statistics** counts edges, faces and objects. Enable **Show nested components** to include geometry buried inside definitions when assessing complexity.

- **Purge Unused** removes unreferenced definitions, materials, tags and styles. A hidden instance still references its definition. Save reusable assets separately before purging a library model.

- **Fix Problems** runs the model validity repair. For missing solid volume, inspect open edges and internal faces separately. A valid surface model can still have open boundaries.
