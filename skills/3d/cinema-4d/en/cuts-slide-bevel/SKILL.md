---
name: cinema-4d-cuts-slide-bevel
title: "Loop cuts, sliding edges and live bevels"
description: "Control supporting edges by inserting loops, redistributing existing points or generating a chamfer."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Slide", "Bevel Deformer", "Loop Cut", "Bevel", "Subdivision"]
sources:
  - title: "Cinema 4D 2026 · Path/Loop Cut · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLKNIFEPATH-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Slide Tool"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/XSLIDETOOL.html"
  - title: "Cinema 4D 2026 · Bevel Tool · Tool Option"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/XBEVELTOOL-MDATA_BEVEL_GROUP_OPTION.html"
  - title: "Cinema 4D 2026 · Bevel Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OBEVEL.html"
---

# Loop cuts, sliding edges and live bevels

Control supporting edges by inserting loops, redistributing existing points or generating a chamfer.

- On editable polygons press **K~L** for **Loop/Path Cut**. Loop follows quad flow. Path lets you guide the route. Set **Number of Cuts** and use proportional Offset for a halfway split at 50%.

- Select edges and press **M~O** for Slide. Drag along adjacent faces. **⌘** (Windows **Ctrl**) duplicates edges as you drag, **⇧** pushes them along normals.

![Loop Cut (K~L) · Bevel (M~S) · Subdivision (Rounded profile)](./assets/controls.svg)

- **M~S** activates Bevel. Fixed Distance keeps the width independent of edge length. Increase Subdivision for extra profile segments and use Limit near short edges.

- For an adjustable result **⇧+Click** the Bevel Deformer with the mesh selected. Restrict it by angle or edge selection. Place it before SDS to feed the extra loops into smoothing.
