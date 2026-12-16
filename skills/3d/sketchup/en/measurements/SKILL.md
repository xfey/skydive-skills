---
name: sketchup-measurements
title: "Measurements box and segment input"
description: "Enter lengths, paired dimensions, angles and segment counts without leaving the active tool."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Measurements", "VCB", "Rectangle", "Segments"]
sources:
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/en/using-measurements-box"
  - title: "SketchUp · Drawing Basic Shapes"
    url: "https://help.sketchup.com/en/sketchup/drawing-basic-shapes"
  - title: "SketchUp · Drawing Arcs"
    url: "https://help.sketchup.com/en/sketchup/drawing-arcs"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Measurements box and segment input

Watch **Measurements** at bottom right (also called the VCB). Start the operation, move to establish direction, type directly and press **Return** (Windows **Enter**). Leave focus in the drawing area.

- **Line** (`L`) takes a length. `750` uses **Window → Model Info → Units**. `750mm` or `0.75m` overrides the model unit for this entry.

- **Rectangle** (`R`) takes `x,y` after the first corner. Use **⌥** (Windows **Ctrl**) to start at the center. Drag into the target quadrant, then type `900mm,600mm`. Retype `,450mm` to change only the second dimension. Decimal-comma locales generally separate dimensions with `;`.

![Rectangle  ·  900mm,600mm · Arc  ·  chord and bulge](./assets/controls.svg)

- **Draw → Shapes → Rotated Rectangle** takes width and angle after the first edge. Type `900mm,30` to swing a 900 mm side through 30°.

- **Rotate** (`Q`) takes degrees after setting the pivot and baseline. Start turning, enter `30` for 30°, or use `-30` to reverse that direction. A slope such as `3:12` gives rise over run.

- **Circle** (`C`) takes radius after the center. Immediately after drawing, type `24s` for 24 sides. The suffix also sets segments on the last arc.

- Retype a value before switching tools or starting the next shape to revise the last operation. Check the live field label, especially when an arc changes from chord to bulge.
