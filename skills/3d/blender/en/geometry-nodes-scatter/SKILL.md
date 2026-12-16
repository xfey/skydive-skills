---
name: blender-geometry-nodes-scatter
title: "Geometry Nodes Poisson density, vertex weights and proximity masks"
description: "Combine a painted weight field with distance to a target mesh to control instance density."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "scatter", "Poisson Disk", "Geometry Proximity", "vertex group"]
sources:
  - title: "Blender 4.5 · Distribute Points on Faces"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/point/distribute_points_on_faces.html"
  - title: "Blender 4.5 · Instance on Points Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/instance_on_points.html"
  - title: "Blender 4.5 · Geometry Proximity Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/sample/geometry_proximity.html"
  - title: "Blender 4.5 · Named Attribute Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/read/named_attribute.html"
  - title: "CG Cookie · Geometry Nodes proximity effect"
    url: "https://www.youtube.com/watch?v=Zvi8wFpekGM"
---

# Geometry Nodes Poisson density, vertex weights and proximity masks

Distance Min limits spacing between point origins. Density Factor controls where points can survive.

- On the distribution mesh create a vertex group. In **Geometry Nodes → New**, use **Shift+A** to add **Distribute Points on Faces**. Connect input geometry to **Mesh**.

- Choose **Poisson Disk**. Try **Distance Min 0.4 m**, **Density Max 12** per square meter. Set **Named Attribute** to Float and enter the exact group name.

- Read the exclusion mesh through **Object Info → Relative** with **As Instance** off. Feed geometry to **Geometry Proximity → Faces** and clamp **Map Range** from **0.3…1.2 m** to **0…1** on Distance.

![Density mask · Distance · Falloff · Density Factor](./assets/setup-net.svg)

- Use **Math → Multiply** on the remapped distance and named attribute. Connect to **Density Factor**. Increase mesh resolution for sharper painted boundaries.

- Connect Points and Rotation to **Instance on Points**. A second **Object Info** with **As Instance** enabled supplies the instance geometry.

- Use **Join Geometry → Group Output** to keep both mesh and instances. Extend the zero band by the instance radius to prevent overhang.

![Exclusion zone · Uniform density · Weight × distance](./assets/result-scatter.svg)
