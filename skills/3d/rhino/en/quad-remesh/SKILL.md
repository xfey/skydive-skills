---
name: rhino-quad-remesh
title: "QuadRemesh density, guides and SubD output"
description: "Guide edge flow and distribute a target quad budget before converting to SubD."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["QuadRemesh", "Guide Curves", "SubD", "Symmetry", "Adaptive Size"]
sources:
  - title: "McNeel · Rhino 8 · QuadReMesh"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/quadremesh.htm"
  - title: "McNeel · Rhino 8 · ToNURBS"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/tonurbs.htm"
---

# QuadRemesh density, guides and SubD output

Open **Mesh → Edit Tools → Quad Remesh** (`_QuadRemesh`) and enable Preview. The target count is approximate.

- Use **Target Quad Count** for a polygon budget or **Target Edge Length** for a physical size. **Adaptive Size** runs from 0 for uniform sizes toward 100 for curvature-based concentration.

- **Detect Hard Edges** uses a 30° break threshold. Disable it for noisy scan facets. **Symmetry Axis** mirrors across the center plane of the bounding box on the selected axis.

![QuadRemesh density, guides and SubD output · Uniform / Adaptive / Guide curve](./assets/controls.svg)

- Add **Guide Curves** on the input. **Approximate** biases direction, **Create Edge Ring** steers the ring and **Create Edge Loop** follows the guide most strongly.

- Enable **Convert to SubD** for immediate smooth editing. **Interpolate SubD** fits the limit surface through mesh vertices. Without interpolation the mesh supplies the control cage.
