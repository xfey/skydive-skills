---
name: affinity-designer-live-corners
title: "Live corners and Bake Appearance"
description: "Set local radii and corner profiles before committing them to curve nodes."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Rounded", "Straight", "Concave", "Corner Tool", "Bake Appearance"]
sources:
  - title: "Affinity Designer 2 · Corner Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_corner.html"
  - title: "Affinity Designer 2 · Cornering shapes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/corneringShapes.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Live corners and Bake Appearance

Set local radii and corner profiles before committing them to curve nodes.

1. Choose **Corner Tool (C)** and drag from a sharp node. The red ring sets the rounding circle. Applying a corner converts a parametric shape to curves and replaces its shape-specific handles. To target several corners, **Shift-click** the intended nodes before dragging.

2. Enter **Radius** for a precise size. Set **Corner type** to **Rounded** for a fillet, **Straight** for a chamfer, **Concave** for an inward arc or **Cutout** for a recess.

![Live corners and Bake Appearance · Rounded · Straight · Concave](./assets/controls.svg)

3. Reselect the original corner and drag the ring center to revise it. **None** restores the sharp profile. **⌘-drag** (**Ctrl+drag**) the outline to reshape it while preserving the radius.

4. Click **Bake Appearance** when the arc needs individual nodes and handles. This converts the result to curves and removes the live corner control.
