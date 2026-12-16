---
name: sketchup-rotate-array
title: "Rotate axes and radial copy arrays"
description: "Set an arbitrary hinge, repeat an angle or divide a sector without overlapping the start."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rotate", "Radial Array", "Protractor", "Copy"]
sources:
  - title: "SketchUp · Flipping, Mirroring, and Rotating"
    url: "https://help.sketchup.com/en/sketchup/flipping-mirroring-rotating-and-arrays"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/en/using-measurements-box"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Rotate axes and radial copy arrays

**Tools → Rotate** (`Q`) shows a protractor. Preselect objects. Hover over a face and hold **Shift** to lock its orientation, or press **↑** for a vertical rotation axis.

- Click the pivot, then a point defining the zero ray. Swing and enter `30` for 30°. To use a hinge line instead, press at one end and drag along the axis before setting the reference ray.

- Tap **⌥** (Windows **Ctrl**) to enable Copy before completing the rotation. The first copy fixes both angle and direction. The pivot can be outside the object.

![30° × 11  ·  closed ring · 90° / 3  ·  open sector](./assets/controls.svg)

- For a full ring of **N** positions, use **360° ÷ N** and make **N − 1** copies. With 30° enter `*11` or `x11` (also `11x`) for 12 positions. A twelfth copy lands on the original.

- For a partial arc, put the first copy at the final angle, e.g. 90°. Type `/3` (also `3/`) and confirm. Two intermediate copies appear at 30° and 60°.

- Copy rotation also turns each object’s local axes. To edit all shapes together, make the seed a component before arraying.
