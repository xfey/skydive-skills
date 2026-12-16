---
name: sketchup-sandbox-mesh
title: "Sandbox terrain, Smoove and mesh density"
description: "Triangulate contours, shape a grid and refine only the facets that need more control."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sandbox", "From Contours", "Smoove", "Add Detail", "Flip Edge"]
sources:
  - title: "SketchUp · Creating 3D Terrain"
    url: "https://help.sketchup.com/en/sketchup/creating-terrain-scratch"
  - title: "SketchUp · Sculpting and Fine Tuning Terrain"
    url: "https://help.sketchup.com/en/sketchup/sculpting-and-fine-tuning-terrain"
  - title: "SketchUp · Softening, Smoothing, and Hiding Geometry"
    url: "https://help.sketchup.com/en/sketchup/softening-smoothing-and-hiding-geometry"
---

# Sandbox terrain, Smoove and mesh density

**Draw → Sandbox → From Contours** triangulates selected edges at their actual elevations. Inspect from the side first. Coplanar contours produce a flat triangulated irregular network (TIN).

- **From Scratch** creates a rectangular grid. Type grid spacing such as `2m` while spacing is active, then define the first corner, length and width. Halving spacing roughly quadruples the triangles.

- Open the generated terrain group. Choose **Tools → Sandbox → Smoove**, type a radius, click the influence center and move vertically. Enter a displacement for exact rise or fall.

![From Scratch  ·  grid spacing · Smoove  ·  radius of influence](./assets/controls.svg)

- A larger radius spreads deformation over more vertices. A radius smaller than the grid pitch may catch only one vertex. Preselect a patch to move a defined region.

- **Add Detail** inserts vertices into selected facets or an edge. Set the new height or hold **Shift** to move horizontally. Refine locally before another Smoove pass.

- Use **View → Hidden Geometry** and **Flip Edge** to swap the diagonal of adjacent triangles. This changes the slope between four vertices without adding a vertex.
