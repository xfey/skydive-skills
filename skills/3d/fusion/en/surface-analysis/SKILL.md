---
name: fusion-surface-analysis
title: "Curvature combs and zebra reflection analysis"
description: "Read edge curvature and distinguish position, tangent and curvature continuity across a seam."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Curvature Comb Analysis", "Zebra Analysis", "Continuity"]
sources:
  - title: "Autodesk Fusion · Analyze curvature of edges"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-DAAFFB13-712B-443D-B8E7-EE305BCE7F33.htm"
  - title: "Autodesk Fusion · Analyze surface continuity"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm"
---

# Curvature combs and zebra reflection analysis

Use **Design → Inspect** to evaluate continuity. A comb samples a curve while zebra stripes show reflections across faces.

- **Curvature Comb Analysis** takes edges. Teeth grow with curvature. A straight segment has zero curvature and a circular arc has constant curvature 1/R.

- Increase **Density** to resolve short transitions. **Scale** magnifies the teeth. Compare neighboring edges at the same scale to identify jumps.

![Reflection stripes at a seam](./assets/controls.svg)

- **Zebra Analysis** projects stripes on the selected body. Change **Direction** and **Repeats** until several stripes cross the seam.

- Misaligned stripes suggest a crease. Stripes that meet with a kink suggest G1. Smooth crossings suggest G2. Edit the saved analysis under **Browser → Analysis** to compare another direction.
