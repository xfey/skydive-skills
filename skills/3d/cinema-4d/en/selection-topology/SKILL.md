---
name: cinema-4d-selection-topology
title: "Loop, ring and Phong boundary selections"
description: "Pick a continuous edge chain, parallel edges across faces or a region bounded by shading breaks."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Loop Selection", "Ring Selection", "Phong Break"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Loop Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLLOOPSELECTION.html"
  - title: "Cinema 4D 2026 · Ring Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLRINGSELECTION.html"
  - title: "Cinema 4D 2026 · Phong Break Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLPHONGSELECTION.html"
---

# Loop, ring and Phong boundary selections

Pick a continuous edge chain, parallel edges across faces or a region bounded by shading breaks.

- In Edge mode press **U~L** for Loop Selection. Press U then L in sequence. Hover near the desired edge to preview the connected route through vertices.

- **U~B** starts Ring Selection. It steps across opposite edges of successive quads. The selected edges need not share vertices.

![Loop Selection (U~L) · Ring Selection (U~B) · Phong Break (U~N)](./assets/controls.svg)

- A pole, triangle or open border can stop traversal. Use **⇧+Click** on another preview to extend the selection across a discontinuity.

- **U~N** invokes Phong Break Selection. Use Edge mode for the boundary or Polygon mode for the enclosed faces. Store the result with **⇧C → Store Selection** for later reuse.
