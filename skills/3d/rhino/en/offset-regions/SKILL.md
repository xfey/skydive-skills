---
name: rhino-offset-regions
title: "Offset corners and CurveBoolean regions"
description: "Control corner treatment and extract closed boundaries from overlaps."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Offset", "CurveBoolean", "Round", "Pick region", "CombineRegions"]
sources:
  - title: "McNeel · Rhino 8 · Offset"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/offset.htm"
  - title: "McNeel · Rhino 8 · CurveBoolean"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/curveboolean.htm"
---

# Offset corners and CurveBoolean regions

**Curve → Offset → Offset Curve** (`_Offset`) takes a distance and a side pick. **ThroughPoint** locates the offset by a point.

- Use **BothSides** for paired contours. On open curves choose a flat or round **Cap** to connect ends. **Loose** moves edit points and relaxes distance accuracy.

- At outside corners choose **Sharp**, **Round**, **Smooth**, **Chamfer** or **None**. On the inside a distance greater than the local radius can make loops.

![Offset corners and CurveBoolean regions · Round / Pick region / CombineRegions](./assets/controls.svg)

- Run **Curve Boolean** (`_CurveBoolean`), select the crossing curves and finish. Click inside each area to keep, click again to deselect. **CombineRegions** drops internal divisions between adjoining choices.

- Set **Output** to curves or surfaces and **DeleteInput** to None, All or Used. None retains every source curve for other region combinations.
