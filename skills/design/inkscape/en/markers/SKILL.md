---
name: inkscape-markers
title: "Marker placement and scaling"
description: "Attach reusable shapes to path starts, intermediate nodes and ends."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Markers", "Arrowheads", "Objects to Marker", "Orientation"]
sources:
  - title: "Inkscape · Guide · Markers"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/markers.html"
  - title: "Inkscape · 1.4.2 source · marker-combo-box.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/marker-combo-box.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Marker placement and scaling

Attach reusable shapes to path starts, intermediate nodes and ends.

1. In **Object → Fill and Stroke → Stroke style**, use the three **Markers** selectors for start, middle and end. Middle markers appear at internal vertices.

2. Open a marker’s controls to adjust its size and reference offset. Link width and height for proportional scaling. Enable stroke scaling to follow line weight.

![Marker placement and scaling · End marker · Middle markers · Reverse direction](./assets/controls.svg)

3. Choose automatic orientation to follow the tangent. **Path → Reverse** changes the start and end positions, affecting directional markers.

4. For custom artwork use **Object → Objects to Marker** on a copy. Apply the resulting document marker to a path and adjust its reference position.
