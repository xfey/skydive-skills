---
name: rhino-surface-reflections
title: "Surface directions, zebra stripes and environment maps"
description: "Inspect UV orientation and distinguish gaps, tangent breaks and curvature changes in reflections."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Dir", "Zebra", "EMap", "G0", "G1", "G2"]
sources:
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dir.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zebra.htm"
  - title: "McNeel · Rhino 8 · EMap"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/emap.htm"
---

# Surface directions, zebra stripes and environment maps

**Analyze → Direction** (`_Dir`) exposes U, V and normal arrows. A surface normal follows the ordered cross product U × V.

- Inspect **Flip** before offsetting an open face. **UReverse**, **VReverse** and **SwapUV** change parameter orientation. Closed solids maintain outward normals.

- Run **Analyze → Surface → Zebra** (`_Zebra`) across adjacent faces. Rotate the view and switch stripe direction to make the bands cross the seam.

![Surface directions, zebra stripes and environment maps · G0 / G1 / G2](./assets/controls.svg)

- Offset stripes suggest a tangent break. Meeting stripes with a kink suggest G1 only. Smooth stripe flow is consistent with G2. Refine the analysis mesh before interpreting jagged bands.

- **Environment Map** (`_EMap`) reflects a chosen image for broader highlight checks. Hide edges and isocurves to see uninterrupted reflections. The image belongs to the analysis display.
