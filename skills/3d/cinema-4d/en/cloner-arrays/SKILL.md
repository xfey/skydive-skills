---
name: cinema-4d-cloner-arrays
title: "Cloner spacing, grids and radial arrays"
description: "Choose a fixed step to grow an array or a fixed span to redistribute clones."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cloner", "Linear", "Grid", "Radial"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloner Object · Transform"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_MG_TRANSFORM_GROUPTRANSFORM.html"
---

# Cloner spacing, grids and radial arrays

Choose a fixed step to grow an array or a fixed span to redistribute clones.

- Select the source and **⌥+Click** (Windows **Alt+Click**) **MoGraph → Cloner**. In **Object** choose the layout. In 2026.1+ use Basic distribution for these patterns.

- In **Linear**, Per Step adds an increment between neighbors. For N clones the span is (N − 1) × step. **End Point** interpolates to a fixed last transform.

![Linear (8 gaps × 20 = 160) · Grid (9 × 3 × 1 = 27) · Radial (360° ÷ 9 = 40°)](./assets/controls.svg)

- **Grid** multiplies X, Y and Z counts. Set one axis to 1 for a sheet. Choose per-step sizing for constant gaps between centers. **Honeycomb** offsets alternating rows or columns.

- For a full **Radial** ring set Plane and Radius. Equal spacing gives 360° ÷ N. Use **Transform** to reorient every source locally without changing the ring radius.
