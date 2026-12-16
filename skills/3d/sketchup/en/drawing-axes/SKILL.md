---
name: sketchup-drawing-axes
title: "Local drawing axes and reset"
description: "Align rectangle and inference directions to a face while preserving model geometry."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Axes", "Align Axes", "Reset", "Drawing Plane"]
sources:
  - title: "SketchUp · Adjusting the Drawing Axes"
    url: "https://help.sketchup.com/en/sketchup/adjusting-drawing-axes"
  - title: "SketchUp · Introducing Drawing Basics and Concepts"
    url: "https://help.sketchup.com/en/sketchup/introducing-drawing-basics-and-concepts"
---

# Local drawing axes and reset

**Tools → Axes** relocates the drawing frame. Enable **View → Axes** to see the solid positive and dotted negative directions.

- Click the new origin, a point along positive red, then a point on the green side of the red–green plane. The blue direction follows from those two axes.

- Before placing the first direction, **⌘** (Windows **Alt**) cycles the active axis. Double-click to move the origin while retaining orientation.

![Origin → red → green · Reset  ·  default axes](./assets/controls.svg)

- Right-click a face → **Align Axes** for a quick working frame. Start a rectangle on that plane and use red/green inferences to follow its edges.

- Right-click an axis → **Move** for numeric translations and rotations. The frame moves while existing edges stay put. Save **Axes Location** in a scene to recall it.

- Right-click a visible axis → **Reset** to return to the default frame. **Hide** only removes the display. A component’s **Change Axes** edits its own insertion frame.
