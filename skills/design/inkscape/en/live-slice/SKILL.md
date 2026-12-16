---
name: inkscape-live-slice
title: "Live Slice lines and separated parts"
description: "Change the position of a straight division while retaining the source outline."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Slice", "LPE", "Slice line", "Allow Transforms"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-slice.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-slice.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Live Slice lines and separated parts

Change the position of a straight division while retaining the source outline.

1. Select a path and add **Slice** from **Path → Path Effects**. Use **N** to expose the line crossing the source.

2. Drag either endpoint to rotate the line or its middle to slide both ends together. Vertical and horizontal controls recenter the line.

![Live Slice lines and separated parts · Slice line · Two parts · Further divisions](./assets/controls.svg)

3. Style the generated parts separately. Enable **Allow Transforms** to reposition parts while retaining the relationship to the cut.

4. Add another Slice for further divisions. Toggle rows individually to identify the line responsible for each boundary.
