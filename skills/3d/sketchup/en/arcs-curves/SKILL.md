---
name: sketchup-arcs-curves
title: "Arcs, circles and editable curves"
description: "Choose a curve by its defining points and preserve radius and segment controls for later edits."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["2 Point Arc", "Circle", "Weld Edges", "Explode Curve"]
sources:
  - title: "SketchUp · Drawing Basic Shapes"
    url: "https://help.sketchup.com/en/sketchup/drawing-basic-shapes"
  - title: "SketchUp · Drawing Arcs"
    url: "https://help.sketchup.com/en/sketchup/drawing-arcs"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/en/sketchup/dividing-splitting-and-exploding-lines-and-faces"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Arcs, circles and editable curves

**Draw → Arcs → 2 Point Arc** (`A`) starts at one endpoint. Click the second to fix the chord, pull out the bulge and click or type its height. For a 50 mm radius in a millimeter model, type `50r` with a chord no longer than 100 mm.

- Watch for **Tangent to Edge** when continuing an edge. Use the magenta tangent cue on adjoining edges to fit a fillet. A semicircle inference puts the bulge at half the chord.

- **Arc** starts at the center, then takes radius and sweep angle. **Pie** retains both radial edges to close a sector. **3 Point Arc** passes through the intermediate point.

![2 Point Arc  ·  bulge · Pie  ·  center and sweep](./assets/controls.svg)

- **Circle** (`C`) takes a center and radius. Before placing the center enter a side count, or type `48s` just after completion. Doubling the count doubles the facets along an extrusion.

- Select an intact curve’s rim → **Entity Info** to change **Radius** or **Segments** where editable. Intersections can split the curve and remove these controls.

- Right-click → **Explode Curve** releases individual edges. **Weld Edges** joins a chain for selection as a generic curve without reconstructing analytic radius controls.
