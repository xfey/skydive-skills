---
name: inkscape-paint-bucket
title: "Visible-region filling and gap closure"
description: "Trace a bounded screen region into a separate filled path."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Paint Bucket Tool", "Threshold", "Close gaps", "Grow/shrink"]
sources:
  - title: "Inkscape · Guide · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 source · flood-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/flood-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Visible-region filling and gap closure

Trace a bounded screen region into a separate filled path.

1. Pick **Paint Bucket (U)** and click inside a visible region. The tool samples rendered pixels, including boundaries formed by several objects.

2. Choose a channel and adjust the threshold. Higher tolerance crosses larger color differences and may spill into adjacent regions.

![Visible-region filling and gap closure · Open gap · Close gaps · Grow fill](./assets/controls.svg)

3. Use **Close gaps** for narrow breaks. Apply a small positive **Grow/shrink by** to extend the new fill underneath boundary strokes.

4. Zoom in for finer tracing while keeping the boundary visible. The new path is independent and will not follow later edits to the enclosure.
