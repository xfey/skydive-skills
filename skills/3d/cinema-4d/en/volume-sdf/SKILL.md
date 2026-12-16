---
name: cinema-4d-volume-sdf
title: "Volume Builder SDF operations and meshing"
description: "Combine shapes as signed distances before extracting one surface with Volume Mesher."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Volume Builder", "SDF", "Union", "Subtract", "Intersect"]
sources:
  - title: "Cinema 4D 2026 · Volume Builder · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEBUILDER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Volume Mesher · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMETOMESH-ID_OBJECTPROPERTIES.html"
---

# Volume Builder SDF operations and meshing

Combine shapes as signed distances before extracting one surface with Volume Mesher.

- In Object Manager nest **Volume Mesher → Volume Builder → source objects**, outer parent first. Set the Builder’s Volume Type to **Signed Distance Field**. Prefer closed solids for unambiguous interiors.

- Use the Builder’s **Objects** list for evaluation order. Start with A at the bottom. Place B above A and choose B’s mode. Folders isolate a subexpression before combining it with the remaining layers.

![Union (A ∪ B) · Subtract (A − B) · Intersect (A ∩ B)](./assets/controls.svg)

- **Union** keeps both interiors, **Subtract** removes B from A, **Intersect** retains shared space. Swap A and B to reverse the cut. Move either source to update the result.

- Start with several voxels across the smallest opening. At 2 cm voxel size a 6 cm channel spans only three samples. Lower Voxel Size before adjusting the Mesher’s Adaptive reduction.
