---
name: blender-decimate-modes
title: "Decimate ratios, reverse subdivision and planar delimiters"
description: "Reduce triangle count, undo regular grid subdivision or dissolve coplanar boundaries selectively."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Decimate", "Collapse", "Un-Subdivide", "Planar"]
sources:
  - title: "Blender 4.5 · Decimate Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/decimate.html"
---

# Decimate ratios, reverse subdivision and planar delimiters

Decimate evaluates the geometry above it in the stack. The three modes measure complexity differently.

- In Object Mode choose **Modifiers → Add Modifier → Decimate**. Keep the modifier live to compare the evaluated count with the editable source.

- **Collapse → Ratio** is based on triangles. For 80,000 input triangles and a target of 20,000 start at **0.25**. Preserved quads can make the displayed face count differ.

- Enable **Triangulate** to keep triangles produced during collapse. Use the vertex group and its invert control to localize reduction.

![Topology after reduction](./assets/controls.svg)

- **Un-Subdivide** suits regular subdivided grids. Two iterations roughly reverse one subdivision. Edits that break the pattern can leave diagonal boundaries.

- **Planar → Angle Limit** dissolves shallow changes in face normals. Start at **1°** and use **Delimit** to preserve material, seam or UV boundaries. Place normal transfer after reduction.
