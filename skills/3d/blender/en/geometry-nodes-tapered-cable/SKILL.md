---
name: blender-geometry-nodes-tapered-cable
title: "Sweep a tapered cable with Geometry Nodes"
description: "Drive a circular profile with spline position to taper a cable while keeping its path editable."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Curve to Mesh", "Spline Parameter", "cable"]
sources:
  - title: "Blender 4.5 · Curve to Mesh Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/curve/operations/curve_to_mesh.html"
  - title: "Blender 4.5 · Set Curve Radius Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/curve/write/set_curve_radius.html"
---

# Sweep a tapered cable with Geometry Nodes

Start with an open Bézier curve at unit scale. A profile radius of 10 mm and an end multiplier of 0.3 produce a 3 mm tip.

1. In Geometry Nodes click **New**. Insert **Set Curve Radius** between **Group Input** and **Curve to Mesh** using **Shift+A**. Send Mesh to **Group Output**.
2. Connect **Curve Circle** to **Profile Curve**, **Resolution 12**, **Radius 0.01 m**. Enable **Fill Caps**. A missing profile produces loose edges.
3. Add **Spline Parameter**. Connect **Factor** to **Map Range · Value** and map **0…1 → 1…0.3**.

![Sweep inputs · Radius · Curve to Mesh · Curve to Mesh](./assets/setup-net.svg)

4. Wire the result to **Set Curve Radius · Radius**. Leave **Curve to Mesh · Scale** at its default so the taper is applied once.
5. Swap the two destination values to reverse the taper. The factor restarts at zero for every spline. Join disconnected segments first for a single continuous taper.
6. If the bend facets along its length, raise the path resolution. If the silhouette is polygonal around its circumference, raise the circle resolution instead.

![Radius along the spline · 10 mm · start · 3 mm · tip](./assets/result-taper.svg)
