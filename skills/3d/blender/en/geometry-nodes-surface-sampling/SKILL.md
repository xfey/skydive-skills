---
name: blender-geometry-nodes-surface-sampling
title: "Surface sampling, ray hits and indexed lookup"
description: "Transfer fields between meshes using spatial proximity, directed rays or matching element indices."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Sample Nearest Surface", "Raycast", "Sample Index"]
sources:
  - title: "Blender 4.5 · Sample Nearest Surface Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.html"
  - title: "Blender 4.5 · Raycast Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/sample/raycast.html"
  - title: "Blender 4.5 · Sample Index Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/sample/sample_index.html"
---

# Surface sampling, ray hits and indexed lookup

The source geometry supplies the values. The receiving geometry supplies the locations where the field is evaluated.

- In Geometry Nodes use **Shift+A → Object Info** with **Relative** space and **As Instance** off for the source mesh. Route the receiver through **Store Named Attribute**.

- For proximity use **Sample Nearest Surface**. Connect source geometry to Mesh and a source field to Value. Leave **Sample Position** at the receiver’s Position.

- Match the data type and connect the sampled result to the storage Value. Face interpolation smooths point samples but can pick an unintended side across a gap.

![Three lookup rules](./assets/controls.svg)

- For one-way projection use **Raycast** with the source as target geometry. Set **Ray Direction** and **Ray Length**. Drive storage Selection with **Is Hit** to exclude misses.

- For corresponding topology choose **Sample Index**, set the source domain and feed receiver **Index** to Index. Reordering elements breaks correspondence even when counts match.
