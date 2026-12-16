---
name: blender-geometry-nodes-scatter
title: "Scatter instances with a painted mask and path clearance"
description: "Multiply vertex weights by a proximity falloff to keep Poisson-distributed rocks clear of a path."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Scatter instances with a painted mask and path clearance

Use a subdivided terrain, a road mesh following its surface and a rock with its origin at the base. Apply scale on the terrain.

1. Paint a vertex group named **Rocks** on the terrain. In Geometry Nodes click **New**. Use **Shift+A** to add **Distribute Points on Faces**. Connect Group Input geometry to **Mesh**.
2. Select **Poisson Disk**, **Distance Min 0.4 m**, **Density Max 12**. Feed **Named Attribute** (Float, **Rocks**) into the first input of **Math → Multiply**.
3. Use **Object Info** for the road, **Relative** space, **As Instance** off. Connect Geometry to **Geometry Proximity** (Faces). Remap Distance in a clamped **Map Range** from **0.3…1.2 m** to **0…1**.

![Density mask · Distance · Falloff · Density Factor](./assets/setup-net.svg)

4. Connect the remapped result to the other Multiply input and send the product to **Density Factor**. Add terrain vertices if the painted boundary is too coarse.
5. Wire **Points** and **Rotation** to the matching sockets on **Instance on Points**. A second **Object Info** with the rock and **As Instance** enabled supplies **Instance**.
6. Join instances and original terrain with **Join Geometry → Group Output**. Increase the zero-density distance if wide rocks overhang the road. Clearance is measured to their origins.

![Road clearance · Uniform density · Weight × distance](./assets/result-scatter.svg)
