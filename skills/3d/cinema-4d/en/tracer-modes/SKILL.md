---
name: cinema-4d-tracer-modes
title: "Tracer paths, connection modes and trail length"
description: "Tracer can accumulate positions over time or connect many current positions into a spline."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Trace Paths", "Connect All Objects", "Connect Elements"]
sources:
  - title: "Cinema 4D 2026 · Tracer · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_TRACER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
---

# Tracer paths, connection modes and trail length

Tracer can accumulate positions over time or connect many current positions into a spline.

- Choose **MoGraph → Tracer** and populate **Trace Link** in connection order. Use **Handle Cloners → Immediate Clones** to follow the first clone level instead of the generator axis.

- **Trace Paths** records motion. Sample Step 1 samples every frame. **Limit → From End** with Amount 24 keeps a moving 24-frame tail. **From Start** keeps the beginning.

![Trace Paths (Time) · Connect All Objects (Single segment) · Connect Elements (Separate segments)](./assets/controls.svg)

- **Connect All Objects** joins entries into one segment. **Connect Elements** builds distinct segments from the traced elements. Rearrange links when the line crosses unexpectedly.

- For a renderable tube put a profile first and Tracer second under Sweep. Use Linear interpolation for corners or a smooth spline for curved trails. Replay from the start to rebuild history.
