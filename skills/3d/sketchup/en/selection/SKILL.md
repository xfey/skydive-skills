---
name: sketchup-selection
title: "Selection windows, clicks and connected sets"
description: "Expand a selection by topology, material or tag and remove unwanted entity types."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Select", "Lasso", "Bounding Edges", "Same Tag"]
sources:
  - title: "SketchUp · Selecting Geometry"
    url: "https://help.sketchup.com/en/sketchup/selecting-geometry"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/en/context-menu-items-entities"
---

# Selection windows, clicks and connected sets

**Tools → Select** (**Space**) picks one entity. Double-click a loose face to include its boundary, or an edge to include its adjoining faces. Triple-click for all connected raw geometry.

- Double-clicking a group or component opens it for editing. Selection inside stops at the editing boundary. A single click on a closed container selects it as a unit.

- Drag from empty space **left to right** for full enclosure. Drag **right to left** to include anything crossed. **Shift+Space** activates Lasso for a freehand boundary.

![Window  ·  fully inside · Crossing  ·  touched or inside](./assets/controls.svg)

- Hold **⌥** (Windows **Ctrl**) to add, **Shift** to toggle or **⇧⌥** (Windows **Shift+Ctrl**) to subtract. These modifiers also work with a selection box.

- Right-click → **Select → Bounding Edges** on faces or **Connected Faces** on edges. **All Connected** follows joined geometry. In mixed selections use **Deselect Edges** to retain faces.

- **All with Same Material** and **All with Same Tag** match assignments across disconnected entities. Options depend on what you right-click.
