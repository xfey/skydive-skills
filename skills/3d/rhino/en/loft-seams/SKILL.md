---
name: rhino-loft-seams
title: "Loft seams, section styles and refitting"
description: "Align section directions and control interpolation and point structure across a loft."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Loft", "Seam", "Rebuild", "Refit"]
sources:
  - title: "McNeel · Rhino 8 · Loft"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/loft.htm"
---

# Loft seams, section styles and refitting

Choose **Surface → Loft** (`_Loft`) and select sections in travel order. Pick open curves near corresponding ends.

- For closed sections drag each seam marker to the corresponding side. **Flip** reverses a direction arrow. **SnapToKnots** restricts seam movement to knots.

- **Normal** spaces the transition evenly. **Loose** follows section control points and can miss the actual sections. **Tight** hugs them more closely around corners.

![Loft seams, section styles and refitting · Staggered seams / Aligned seams](./assets/controls.svg)

- **Straight sections** rules directly between consecutive profiles. **Closed loft** returns from last to first with three or more sections, independent of whether the profiles are closed.

- Choose **Do not simplify** to keep section structure, **Rebuild** for a common point count or **Refit** to bound the fitting error in model units.
