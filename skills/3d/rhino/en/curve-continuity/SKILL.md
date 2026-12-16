---
name: rhino-curve-continuity
title: "Match curve ends and read curvature combs"
description: "Set G0, G1 or G2 continuity and inspect the join at a common graph scale."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Match", "CurvatureGraph", "G0 · Position", "G1 · Tangency", "G2 · Curvature"]
sources:
  - title: "McNeel · Rhino 8 · Match"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/match.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curvature.htm"
---

# Match curve ends and read curvature combs

**Curve → Curve Edit Tools → Match** (`_Match`) reshapes an existing open end to meet a target.

- Pick the end to change first, then the target end. **Average curves** distributes the adjustment across both curves.

- **Position** G0 coincides endpoints. **Tangency** G1 also aligns tangent directions. **Curvature** G2 additionally matches bending at the join.

![Match curve ends and read curvature combs · G0 · Position / G1 · Tangency / G2 · Curvature](./assets/controls.svg)

- Use **Preserve other end** to protect position, tangency or curvature at the far end. **Join** makes a polycurve. **Merge** is available with curvature matching for a single curve.

- Open **Analyze → Curve → Curvature Graph On** (`_CurvatureGraph`). Increase density for more samples and scale for longer teeth. A height jump at a tangent join signals unequal curvature. A side change marks an inflection.
