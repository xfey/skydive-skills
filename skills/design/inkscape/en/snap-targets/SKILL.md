---
name: inkscape-snap-targets
title: "Snap sources and targets"
description: "Choose which geometric points can meet and isolate competing snap candidates."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Snapping", "Bounding Box", "Cusp nodes", "Smooth nodes", "Alignment"]
sources:
  - title: "Inkscape · Guide · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 source · modifiers.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/modifiers.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Snap sources and targets

Choose which geometric points can meet and isolate competing snap candidates.

1. Press **%** to toggle snapping. Expand the magnet menu and switch to advanced controls to expose individual targets.

2. Enable bounding boxes and select corners, edges or centers for layout. For contour work enable nodes and distinguish cusp nodes, smooth nodes and path intersections.

![Snap sources and targets · Box corner · Smooth node · Alignment guide](./assets/controls.svg)

3. Enable grids, guides, page borders or rotation centers only as needed. Read the snap indicator to identify the moving point and its target.

4. Alignment snapping projects guides from nearby objects even across a gap. Hold **Shift** during a move to suspend snapping temporarily.
