---
name: sketchup-offset-divide
title: "Offset loops and divide edges"
description: "Control constant setbacks, tight corners and true subdivision points on an edge."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Offset", "Divide", "Overlap", "Segments"]
sources:
  - title: "SketchUp · Offsetting a Line from Existing Geometry"
    url: "https://help.sketchup.com/en/sketchup/offsetting-line-existing-geometry"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/en/sketchup/dividing-splitting-and-exploding-lines-and-faces"
  - title: "SketchUp · Default Keyboard Shortcuts"
    url: "https://help.sketchup.com/en/default-keyboard-shortcuts"
---

# Offset loops and divide edges

**Tools → Offset** (`F`) traces a planar face boundary. Click near its edge, move inside or outside, then click or type the perpendicular distance, for example `25mm`.

- For an open run, preselect at least two connected coplanar edges. Activate Offset and move to the desired side. Endpoints stay open unless you join them.

- Double-click another face with Offset to repeat the last distance. At narrow returns the tool removes overlaps by default. Tap **⌘** (Windows **Alt**) to retain them.

![Uniform offset  ·  25 mm · Divide  ·  4 equal segments](./assets/controls.svg)

- Right-click a straight edge → **Divide**. Move along it to preview divisions, then type `4` and confirm for four equal segments, with three new interior endpoints.

- **Divide** changes topology. Snap to a new endpoint with **Line** to split a face. Use **Tape Measure** guides instead when the original edge must remain continuous.
