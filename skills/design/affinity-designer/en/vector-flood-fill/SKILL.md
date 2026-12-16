---
name: affinity-designer-vector-flood-fill
title: "Vector flood regions and fill stacking"
description: "Flood intersecting areas with editable shapes and choose how overlapping fills accumulate."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Inside", "In-between", "Add on top", "Vector Flood Fill Tool", "Smart refill"]
sources:
  - title: "Affinity Designer 2 · Vector Flood Fill Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_vectorFloodFill.html"
  - title: "Affinity Designer 2 · Flooding areas"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/floodingAreas.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Vector flood regions and fill stacking

Flood intersecting areas with editable shapes and choose how overlapping fills accumulate.

1. In Designer Persona preselect intersecting shapes or curves and choose **Vector Flood Fill Tool (R)**. Pick a swatch, **⌥-click** (**Alt+click**) a selected area to sample its fill, or choose **Set Bitmap Fill**.

2. Click an enclosed area or drag through several. Without preselection a click can recolor a whole object. **Fill to Visible Boundaries** lets a fill cross incidental divisions made by overlaps.

![Vector flood regions and fill stacking · Inside · In-between · Add on top](./assets/controls.svg)

3. Under **Insertion mode**, **Inside** nests new shapes where possible. **In-between** inserts them between the target and the shape above. For bitmaps **Max Fit** crops to cover, **Min Fit** keeps the image visible and **Stretch** can distort it.

4. Under **Fill mode**, **Add on top** stacks fills in **Appearance**. **Smart refill** prevents duplicate applications of the same texture. **Knockout** replaces the current fill.
