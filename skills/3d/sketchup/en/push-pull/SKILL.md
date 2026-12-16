---
name: sketchup-push-pull
title: "Push/Pull depth, starting faces and through cuts"
description: "Repeat a signed extrusion, keep a dividing face or terminate exactly on a parallel back face."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Push/Pull", "Create New Starting Face", "Opening"]
sources:
  - title: "SketchUp · Pushing and Pulling Shapes into 3D"
    url: "https://help.sketchup.com/en/sketchup/pushing-and-pulling-shapes-3d"
  - title: "SketchUp · Introducing Drawing Basics and Concepts"
    url: "https://help.sketchup.com/en/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · Default Keyboard Shortcuts"
    url: "https://help.sketchup.com/en/default-keyboard-shortcuts"
---

# Push/Pull depth, starting faces and through cuts

**Tools → Push/Pull** (`P`) acts perpendicular to a planar face. Click inside the face, establish the direction and type `120mm` or snap to a reference point.

- Ordinary mode extends adjoining faces where possible. Tap **⌥** (Windows **Ctrl**) for **Create New Starting Face**. The plus cursor keeps the starting face and creates a new extrusion above it.

- Double-click a second face with the tool still active to repeat the last distance. Direction follows face orientation. Repeat in starting-face mode to stack equal depths.

![New starting face · Through to parallel face](./assets/controls.svg)

- For a through opening, draw a closed inner loop on the front within the same editing context. Push its inner face until the cursor infers **On Face** on the parallel rear plane or reports the offset limit, then click.

- The back must contain the entire exit loop. Edges splitting that area, an intervening face or a separate group can leave a cap. Remove only unnecessary dividing edges and repeat.

- A softened curved surface contains several facets. Turn on **View → Hidden Geometry** to pick a single planar facet, or extrude a planar profile along a path with **Follow Me**.
