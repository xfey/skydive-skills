---
name: blender-geometry-nodes-capture-attribute
title: "Capture Attribute domains and field evaluation order"
description: "Preserve values before deformation and distinguish anonymous attributes from named data."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Capture Attribute", "Store Named Attribute", "Fields"]
sources:
  - title: "Blender 4.5 · Capture Attribute Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/attribute/capture_attribute.html"
  - title: "Blender 4.5 · Store Named Attribute Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/attribute/store_named_attribute.html"
  - title: "Blender 4.5 · Set Position Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/write/set_position.html"
---

# Capture Attribute domains and field evaluation order

A field evaluates where it is consumed. Moving a Position node visually to the left does not freeze coordinates.

- In **Geometry Nodes → New** use **Shift+A** to insert **Capture Attribute** on the geometry link before **Set Position**. Choose the **Point** domain.

- Drag **Position** to the empty capture socket to create a vector item. Connect the outgoing geometry through Set Position and on to the consumer.

- After deformation subtract the captured vector from current **Position** with **Vector Math → Subtract**. The result measures displacement. A separate geometry branch that skipped the capture lacks the data.

![Displacement on the point domain](./assets/controls.svg)

- Choose **Face** for one value per polygon or **Face Corner** for discontinuities such as UV seams. Converting to Point can average different corner values together.

- For another modifier or a shader use **Store Named Attribute** on the output geometry. Within the same tree keep the anonymous socket connected until its final use.
