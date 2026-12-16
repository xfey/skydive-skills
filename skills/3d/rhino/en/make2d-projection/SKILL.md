---
name: rhino-make2d-projection
title: "Make2D projections, line classes and registration"
description: "Create current-view or four-view vector drawings and organize visible, hidden and tangent edges."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Make2D", "Intersect", "View", "Third angle · USA", "First angle · Europe"]
sources:
  - title: "McNeel · Rhino 8 · Make2D"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/make2d.htm"
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · ClippingPlane"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/clippingplane.htm"
---

# Make2D projections, line classes and registration

**Drafting → Make 2-D Drawing** (`_Make2D`) converts selected geometry to planar curves. Choose a standard or named view in the drawing options.

- **Projection → View** uses a single view with output on World Top. **CPlane** uses the active plane’s plan view and puts curves on that plane.

- For four views use **Third angle projection** (USA, top above front, right view) or **First angle projection** (Europe, top below front, left view). These use world orthographic directions.

![Make2D projections, line classes and registration · View / Third angle · USA / First angle · Europe](./assets/controls.svg)

- Set the parent layer, then enable **Maintain source layers**, **Hidden lines**, **Tangent edges** or **Clipping plane intersections** as needed. **By output layers** lets line classes inherit destination styles.

- For penetrating objects create the intersection with `_Intersect` and include it in the selection. **Register with previous** aligns compatible repeat projections for overlays.
