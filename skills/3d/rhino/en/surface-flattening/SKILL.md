---
name: rhino-surface-flattening
title: "Developable unrolling and compound flattening"
description: "Choose a flattening method by Gaussian curvature and control allowed distortion."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["CurvatureAnalysis", "UnrollSrf", "Squish", "SquishBack"]
sources:
  - title: "McNeel · Rhino 8 · UnrollSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/unrollsrf.htm"
  - title: "McNeel · Rhino 8 · Squish"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/squish.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curvature.htm"
---

# Developable unrolling and compound flattening

A cylindrical patch can unroll without stretching. Double curvature generally requires changes in length or area.

- Use **Curvature Analysis** (`_CurvatureAnalysis`) in **Gaussian** mode. Near-zero Gaussian curvature suggests a developable region. Check whether seams allow it to open.

- From **Surface → Surface Flattening** choose **Unroll Developable Surface** (`_UnrollSrf`). Select the surface, then any curves or points on it to carry to the plane.

![Developable unrolling and compound flattening · UnrollSrf / Squish](./assets/controls.svg)

- **Explode** separates panels. **Labels** pairs edges on the source and flat pieces. Set an area difference tolerance to flag departures from developability.

- For **Squish** (`_Squish`), bias **Deformation** toward stretching or compression. **PreserveBoundary** resists perimeter changes. Read the area and length report, then use `_SquishBack` for curves drawn on the result.
