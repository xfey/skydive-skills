---
name: autocad-spline-methods
title: "Spline fit points and control vertices"
description: "Choose interpolation or a control polygon and adjust tangency and degree."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Control Vertices", "SPLINE", "SPL", "SPE", "SPLINEDIT"]
sources:
  - title: "AutoCAD · SPLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5E7D51E2-1595-4E0C-85F8-2D7CBD166A08.htm"
  - title: "AutoCAD · SPLINEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5530922C-6828-48B1-804C-EDD9053535BD.htm"
  - title: "AutoCAD for Mac · SPLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1CE964C7-057D-40CF-A112-38CB7283A666.htm"
---

# Spline fit points and control vertices

`SPLINE` (`SPL`) → **Method** offers **Fit** or **CV** (Mac **Draw → Spline**). Both create a NURBS curve.

- **Fit** creates a cubic spline. Tolerance zero passes through the specified points. A positive tolerance lets the curve depart from them.

- Use **Start Tangency** and **End Tangency** for endpoint directions. **Knots** changes how uneven point spacing influences the shape.

![Fit / tolerance 0 · CV / degree 3](./assets/controls.svg)

- **CV** builds a control polygon. Interior vertices pull the curve toward them. For an open clamped curve the first and last polygon edges govern end tangents.

- Choose **Degree** before placing CVs. Degree 3 needs at least four vertices. Higher degrees spread a vertex edit over more spans.

- `SPLINEDIT` (`SPE`) → **Fit Data** changes fit points or tolerance. **Edit Vertex** operates on the control frame and can discard fit data.
