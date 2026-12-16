---
name: inkscape-node-transform
title: "Node transforms and alignment"
description: "Scale or align a subset of nodes while keeping the rest of a path anchored."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Node Tool", "Transform handles", "Align Nodes", "Distribute Nodes"]
sources:
  - title: "Inkscape · Guide · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 source · node-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/node-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Node transforms and alignment

Scale or align a subset of nodes while keeping the rest of a path anchored.

1. Select the path with **N**. Drag a rectangle around the desired nodes. **Shift-click** individual nodes to adjust membership.

2. Enable transformation handles for selected nodes in the toolbar. Drag corners to scale the set. Only connected segments extend beyond the selected range.

![Node transforms and alignment · Node selection · Transform set · Align nodes](./assets/controls.svg)

3. Click a selected node again to toggle rotation and skew handles. Place the pivot before dragging a rotation handle.

4. Keep the Node Tool active and open **Object → Align and Distribute** (**⇧⌘A**, **Ctrl+Shift+A**). Align nodes on a common line or distribute their X or Y coordinates.
