---
name: cinema-4d-spline-generators
title: "Extrude, Lathe, Loft and Spline Mask"
description: "Choose a generator by whether the surface follows a direction, an axis or a sequence of sections."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Spline Mask", "Extrude", "Lathe", "Loft"]
sources:
  - title: "Cinema 4D 2026 · Extrude Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEXTRUDE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Lathe object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLATHE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Loft · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLOFT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Mask · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_SPLINEMASK-ID_OBJECTPROPERTIES.html"
---

# Extrude, Lathe, Loft and Spline Mask

Choose a generator by whether the surface follows a direction, an axis or a sequence of sections.

- Select a closed spline and **⌥+Click** (Windows **Alt+Click**) Extrude. Set **Direction** and **Offset** for depth. Subdivision adds lengthwise segments. Caps and bevels shape the ends.

- For editable holes insert **Spline Mask** under Extrude. Put the outline first and cutter second, choose **A subtract B** and set Axis to their common plane. Swap operands for the inverse.

![Extrude (Closed profile) · Lathe (Angle 360°) · Loft (U × V)](./assets/controls.svg)

- **Lathe** revolves its child profile around the generator’s local Y axis. Move the profile to set radius. Angle controls the arc and Subdivision controls angular facets.

- **Loft** connects child splines in manager order. Match starting points and winding to prevent twisting. Increase U along each section and V between sections.
