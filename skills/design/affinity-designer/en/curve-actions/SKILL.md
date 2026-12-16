---
name: affinity-designer-curve-actions
title: "Join, close, break and reverse curves"
description: "Edit endpoints and path direction while keeping control over curve layers."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Join Curves", "Close Curve", "Break Curve", "Reverse Curve"]
sources:
  - title: "Affinity Designer 2 · Edit curves and shapes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/edit_linesAndShapes.html"
  - title: "Affinity Designer 2 · Node Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_node.html"
  - title: "Affinity Designer 2 · Draw curves and shapes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/draw_linesAndShapes.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Join, close, break and reverse curves

Edit endpoints and path direction while keeping control over curve layers.

1. With **Node Tool (A)**, **Shift-click** two open curves. Snap the intended endpoints together, then click **Action > Join Curves**. A gap between the ends produces a connecting segment.

2. **Close Curve** connects the two ends of one path. Select a node and use **Break Curve** to open the path at that point. Drag one coincident endpoint away to expose the break.

![Join, close, break and reverse curves · Join Curves · Close Curve · Break Curve](./assets/controls.svg)

3. Enable **View > Show Orientation** on the context toolbar. Red marks the segment leading to the end node. **Reverse Curve** swaps direction, changing which segment **Split Curve After Node** bisects.

4. Use **Layer > Geometry > Merge Curves** to store distinct paths on one layer without joining endpoints. **Separate Curves** returns the component paths to individual layers.
