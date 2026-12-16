---
name: cinema-4d-subdivision-phong
title: "SDS weighting and Phong edge breaks"
description: "Subdivision changes the silhouette. Phong interpolation controls how light crosses an existing edge."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Catmull-Clark", "SDS Weight", "Phong Angle"]
sources:
  - title: "Cinema 4D 2026 · Subdivision Surface · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSDS-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Weight Subdivision Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLSETSDSWEIGHT.html"
  - title: "Cinema 4D 2026 · Phong Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPHONG-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Break Phong Shading"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5680.html"
---

# SDS weighting and Phong edge breaks

Subdivision changes the silhouette. Phong interpolation controls how light crosses an existing edge.

- **⌥+Click** (Windows **Alt+Click**) Subdivision Surface over the control mesh. In **Object**, try Viewport 1 and Renderer 2. Each regular Catmull-Clark quad becomes four per level.

- On the editable child select edges and use **M~R**. Drag to increase crease weight. Cinema 4D stores the values in a weight tag. Add support loops when the transition needs a controlled width.

![Catmull-Clark (4× quads per level) · SDS Weight (M~R) · Phong Angle (89° < 90°)](./assets/controls.svg)

- In the **Phong** tag enable **Angle Limit**. At 89° a 90° corner stays sharp while shallower transitions can smooth. Polygon outlines stay in place.

- Run **⇧C → Break Phong Shading** on selected edges. Enable **Use Edge Breaks** and Angle Limit. Set 180° to leave only explicit breaks in control.
