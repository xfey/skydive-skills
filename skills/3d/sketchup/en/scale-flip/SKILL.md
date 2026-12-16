---
name: sketchup-scale-flip
title: "Scale grips, exact sizes and Flip planes"
description: "Resize about a corner or center and mirror across local, parent or custom planes."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Scale", "Flip", "Mirror", "Grips"]
sources:
  - title: "SketchUp · Scaling Your Model or Parts of Your Model"
    url: "https://help.sketchup.com/en/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · Flipping, Mirroring, and Rotating"
    url: "https://help.sketchup.com/en/sketchup/flipping-mirroring-rotating-and-arrays"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Scale grips, exact sizes and Flip planes

**Tools → Scale** (`S`) shows green grips. On a 3D box, a corner scales uniformly, an edge grip changes two dimensions and a face center changes one.

- The opposite grip anchors the operation. Use **⌥** (Windows **Ctrl**) to scale about the center. **Shift** switches proportional behavior while dragging.

- On a single axis enter `2` to double the extent or `500mm` to set the final length. Enter `-1` to mirror at full size about the anchor plane. Center mode keeps the bounding box in place.

![One axis  ·  500 mm · Flip Copy  ·  red plane](./assets/controls.svg)

- **Edit → Flip** (2023+) shows three colored planes. Red reverses X, green Y and blue Z. Click a plane to flip in place or drag it to locate the reflection plane by inference.

- In Flip, tap **⌥** (Windows **Ctrl**) for a mirrored copy. **⌘** (Windows **Alt**) switches between object and parent axes. Hover over an inclined face to acquire a custom magenta plane.
