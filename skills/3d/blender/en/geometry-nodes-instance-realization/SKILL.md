---
name: blender-geometry-nodes-instance-realization
title: "Collection instances, index selection and realization depth"
description: "Choose one collection member per point and realize only the hierarchy needed for geometry edits."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Collection Info", "Pick Instance", "Realize Instances"]
sources:
  - title: "Blender 4.5 · Collection Info Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/input/scene/collection_info.html"
  - title: "Blender 4.5 · Instance on Points Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/instance_on_points.html"
  - title: "Blender 4.5 · Realize Instances Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/realize_instances.html"
---

# Collection instances, index selection and realization depth

Instance transforms can vary per point while mesh data stays shared. Realization expands copies into editable geometry in the evaluated tree.

- In Geometry Nodes use **Shift+A → Collection Info**, select the source collection and enable **Separate Children**. **Reset Children** clears the source transforms for placement at point origins.

- Feed the collection result to **Instance on Points → Instance** and a mesh or point cloud to **Points**. Enable **Pick Instance** to choose a single member per point.

- For N choices connect **Random Value → Integer** with limits **0…N−1** to **Instance Index**. A stable ID keeps the choice attached to a point when order changes.

![From shared sources to mesh edits](./assets/controls.svg)

- Apply per-instance rotations and scales before **Realize Instances**. Place it before mesh operations such as **Merge by Distance**. Unneeded realization increases memory with copy count.

- Disable **Realize All** and set **Depth 1** for just the top level. **Selection** restricts which instances expand. Applying the modifier to the object is a separate operation.
