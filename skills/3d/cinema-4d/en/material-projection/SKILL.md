---
name: cinema-4d-material-projection
title: "Material projections, UVW conversion and Pin Material"
description: "Choose a projector, bake its coordinates or capture a reference pose to keep textures attached."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Stick Texture", "UVW", "Flat", "Cylindrical", "Pin Material"]
sources:
  - title: "Cinema 4D 2026 · Material Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTEXTURE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pin Material Tag"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TSTICKTEXTURE.html"
  - title: "Cinema 4D 2026 · Pin Material Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TSTICKTEXTURE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · UVW From Projection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/55318.html"
---

# Material projections, UVW conversion and Pin Material

Choose a projector, bake its coordinates or capture a reference pose to keep textures attached.

- Select **Material Tag → Projection**. Flat projects along one axis. Cubic uses six directions. Cylindrical wraps a side wall and stretches on caps. Shrink Wrapping gathers the seam at one pole.

- In Texture mode adjust the projection gizmo with **E**, **R**, **T**. Offset U/V slides the image. Doubling Tiles U halves its repeat width. Restrict caps with a separate selection tag.

![Flat (One plane) · Cylindrical (Side wall) · Pin Material (Reference pose)](./assets/controls.svg)

- For editable UVs select the projected tag and run **⇧C → Generate UVW Coordinates**. Choose UVW Mapping and edit the generated UVW tag in UV Edit.

- For a changing mesh add **Pin Material** (formerly Stick Texture) in its neutral pose. Record refreshes a polygon object’s reference. Adding points can invalidate the stored correspondence.
