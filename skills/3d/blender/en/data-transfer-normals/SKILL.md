---
name: blender-data-transfer-normals
title: "Data Transfer face corner normals and mapping distance"
description: "Transfer split normals between surfaces using topology or spatial interpolation and a distance cutoff."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Data Transfer", "Custom Normals", "Face Corner Data", "Mapping"]
sources:
  - title: "Blender 4.5 · Data Transfer Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/modify/data_transfer.html"
  - title: "Blender 4.5 · Geometry Data"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/properties/custom_data.html"
---

# Data Transfer face corner normals and mapping distance

Normals belong to face corners, allowing adjacent faces to shade differently at a shared vertex.

- On the receiving mesh use **F3 → Shade Smooth** and **Modifiers → Add Modifier → Data Transfer**. Choose the reference mesh as **Source**.

- Enable **Face Corner Data → Custom Normals**. Use **Generate Data Layers** if the destination lacks the required layer.

- **Topology** pairs matching indices and requires corresponding topology and order. For different tessellations choose **Nearest Face Interpolated** to sample across a source face.

![Face corner correspondence](./assets/controls.svg)

- Enable **Object Transform** beside Source for world-space alignment. For spatial mapping set **Max Distance** above the surface separation but below the distance to unintended faces.

- Use **Replace** at factor **1** for a full transfer. Restrict it with a vertex group. Put topology changes first, since later normal-writing modifiers can overwrite the transfer.
