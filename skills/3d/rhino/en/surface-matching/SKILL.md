---
name: rhino-surface-matching
title: "MatchSrf edge correspondence and G2 continuity"
description: "Reshape an untrimmed edge while preserving the far edge and controlling isocurve flow."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["MatchSrf", "Zebra", "CurvatureGraph", "G2", "Continuity", "Isocurves"]
sources:
  - title: "McNeel · Rhino 8 · MatchSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/matchsrf.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zebra.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curvature.htm"
---

# MatchSrf edge correspondence and G2 continuity

Use **Surface → Surface Edit Tools → Match** (`_MatchSrf`). Pick the untrimmed edge to change, then the target near the same end. The target can be trimmed.

- Set **Continuity** to Position, Tangency or Curvature. G2 adjusts bending across the seam. **Preserve other end** constrains changes on the opposite edge.

- **Average surfaces** changes both sides when the target is also untrimmed. Leave it off to hold the reference fixed.

![MatchSrf edge correspondence and G2 continuity · End to end / Closest points](./assets/controls.svg)

- Enable **Match edges by closest points** for local mapping along a longer edge. Disable it for end-to-end stretching. **Preserve isocurve direction** retains the source flow, while perpendicular alignment turns rows toward the target edge normal in the tangent plane.

- **Refine match** can add structure to meet distance, tangency and curvature limits. Read the reflection with `_Zebra` and compare cross-edge combs with `_CurvatureGraph`.
