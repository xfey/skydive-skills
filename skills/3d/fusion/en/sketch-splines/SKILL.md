---
name: fusion-sketch-splines
title: "Fit point and control point splines"
description: "Shape a spline through known points or steer its control polygon and inspect the curvature comb."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fit Point Spline", "Control Point Spline", "Curvature Handle"]
sources:
  - title: "Autodesk Fusion · Splines in sketches"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-SKETCH-CREATE-SPLINES.htm"
  - title: "Autodesk Fusion · Create splines in a sketch"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-SPLINES.htm"
  - title: "Autodesk Fusion · Spline degree control reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-REF-SPLINE-DEGREE-CONTROL.htm"
---

# Fit point and control point splines

Choose **Sketch → Create → Spline**. Decide whether the intermediate points must lie on the finished curve.

- **Fit Point Spline** passes through each click. Finish with the check mark. Select a fit point and turn its tangent handle to set local direction.

- Right-click the handle for **Activate Curvature Handle**. Drag its endpoint to change local bending. Extra fit points force more positions and can introduce oscillations.

![How points steer a spline](./assets/controls.svg)

- **Control Point Spline** follows a control polygon. Move interior vertices to reshape a span. **Spline Degree** offers degree 3 or 5. The first and last polygon edges set end tangents on an open clamped spline.

- Right-click the spline → **Toggle Curvature Display**. **Setup Curvature Display** changes comb **Density** and **Scale** without editing the curve.
