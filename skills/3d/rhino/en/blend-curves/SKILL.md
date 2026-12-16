---
name: rhino-blend-curves
title: "Adjustable curve blends and end handles"
description: "Insert a transition with independent G0–G4 constraints at the two ends."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["BlendCrv", "CurvatureGraph", "Tangency", "Curvature", "Continuity"]
sources:
  - title: "McNeel · Rhino 8 · BlendCrv"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/blendcrv.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curvature.htm"
---

# Adjustable curve blends and end handles

**Curve → Blend Curves → Adjustable Curve Blend** (`_BlendCrv`) creates a connecting segment between references.

- Pick near each participating end. Use **BlendStart → PickPoint** for an interior start. **Flip 1 / 2** reverses the approach on the corresponding side.

- Set each end independently. Position, Tangency and Curvature correspond to G0, G1 and G2. G3 and G4 also constrain higher orders of curvature variation.

![Adjustable curve blends and end handles · Independent / Shift](./assets/controls.svg)

- Drag a handle to redistribute the bend. Hold Shift for symmetric edits. Turn on **Show Curvature** to see whether a short handle creates a local peak.

- **Trim** removes excess input at the attachment. **Join** connects the result. Use `_CurvatureGraph` on the full chain to compare both joins.
