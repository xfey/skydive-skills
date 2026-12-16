---
name: blender-geometry-nodes-tapered-cable
title: "Curve to Mesh profile scale and spline falloff"
description: "Map spline length to the Scale socket and tune axial and radial resolution separately."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Curve to Mesh", "Spline Parameter", "Float Curve"]
sources:
  - title: "Blender 4.5 · Curve to Mesh Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/curve/operations/curve_to_mesh.html"
  - title: "Blender 4.5 · Spline Parameter Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/curve/read/spline_parameter.html"
  - title: "Blender 4.5 · Float Curve"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/utilities/math/float_curve.html"
---

# Curve to Mesh profile scale and spline falloff

For a circular profile the swept radius equals profile radius × Scale. A 10 mm profile at 0.3 produces 3 mm.

- On a curve choose **Geometry Nodes → New**. Use **Shift+A** to add **Curve to Mesh** between Group Input and Group Output. Connect the path to **Curve**.

- Connect **Curve Circle** to **Profile Curve**, **Resolution 12**, **Radius 0.01 m**. Enable **Fill Caps**. A missing profile produces loose edges.

- Add **Spline Parameter**. Connect **Factor** to **Map Range · Value** and map **0…1 → 1…0.3**.

![Sweep inputs · Float Curve · Scale · Profile Curve](./assets/setup-net.svg)

- In 4.5 and 5.0 connect Result to **Curve to Mesh → Scale**. For a nonlinear taper insert **Float Curve** on this link, feeding Value with Factor at 1.

- Swap the two destination values to reverse the taper. The factor restarts at zero for every spline. Join disconnected segments first for a single continuous taper.

- If the bend facets along its length, raise the path resolution. If the silhouette is polygonal around its circumference, raise the circle resolution instead.

![Radius along the spline · 10 mm · start · 3 mm · tip](./assets/result-taper.svg)
