---
name: inkscape-insert-delete
title: "Insert nodes and control deletion fitting"
description: "Subdivide segments or remove detail while choosing how neighbors reconnect."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Node Tool", "Insert nodes", "Delete nodes", "Curve fitting"]
sources:
  - title: "Inkscape · Guide · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 source · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Insert nodes and control deletion fitting

Subdivide segments or remove detail while choosing how neighbors reconnect.

1. With **N**, double-click a segment to insert a node at the pointer while retaining the curve.

2. Select adjacent nodes and use **Shift+I** or **Insert** to subdivide each selected segment at its midpoint. Repeat with the new nodes included for denser spacing.

![Insert nodes and control deletion fitting · Subdivide · Curve fit · Remove segment](./assets/controls.svg)

3. **Delete** or **Backspace** removes selected nodes and normally fits the remaining curve. **Shift+Delete** changes the fitting behavior. The preference for preserving shape affects the default.

4. Use **Control+Delete** (**Ctrl+Delete**) to reconnect with a straight segment. To leave a gap select the two bounding nodes and use **⌥Delete** (**Alt+Delete**).
