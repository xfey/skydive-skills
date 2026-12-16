---
name: inkscape-divide-cut
title: "Division and Cut Path"
description: "Use an upper cutter to produce filled pieces or open contour segments."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Division", "Cut Path", "Intersections", "Open paths"]
sources:
  - title: "Inkscape · Guide · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Division and Cut Path

Use an upper cutter to produce filled pieces or open contour segments.

1. Place a cutting path above the target and select both. For a complete cut extend the cutter beyond both sides. Its centerline controls the cut.

2. Use **Path → Division** (**⌘/**, **Ctrl+/**) to split the lower area into closed pieces. The cutter is consumed and the pieces retain the lower style.

![Division and Cut Path · Upper cutter · Closed pieces · Open contours](./assets/controls.svg)

3. Use **Path → Cut Path** (**⌥⌘/**, **Ctrl+Alt+/**) to break the lower contour at intersections. Its fill disappears and there is no new edge across the gap.

4. Give the lower path a visible stroke before cutting. For a gap of a defined width, convert the upper stroke to a path and use **Difference**.
