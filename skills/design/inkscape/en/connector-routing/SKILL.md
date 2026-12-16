---
name: inkscape-connector-routing
title: "Orthogonal connectors and obstacle routing"
description: "Attach endpoints to moving objects and control routing clearance."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Connector Tool", "Orthogonal", "Curvature", "Spacing"]
sources:
  - title: "Inkscape · Guide · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 source · connector-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/connector-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Orthogonal connectors and obstacle routing

Attach endpoints to moving objects and control routing clearance.

1. Use **Connector (O)**. Hover over an object to reveal its connection handle. Drag from that handle to the handle on another object.

2. Move either object with **S**. An attached endpoint follows its object. Drag a free endpoint back onto a connection handle to attach it.

![Orthogonal connectors and obstacle routing · Attached ends · Orthogonal · Obstacle routing](./assets/controls.svg)

3. Choose orthogonal routing for right-angle bends or polyline routing for oblique segments. Increase curvature to round the bends.

4. Mark intervening shapes as obstacles in the toolbar and set spacing. Larger spacing reserves more clearance around the obstacle bounds.
