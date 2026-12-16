---
name: gimp-bezier-paths
title: "Bézier anchors, handles and subpaths"
description: "Control curvature and join components without rasterizing an outline."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Paths", "Bézier", "Anchors", "Handles", "Subpaths"]
sources:
  - title: "GIMP 3.0 — Paths"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-path.html"
  - title: "GIMP 3.0 — Path Properties"
    url: "https://docs.gimp.org/3.0/en/gimp-using-paths-properties.html"
---

# Bézier anchors, handles and subpaths

An anchor fixes a point on the path. Handle direction sets the tangent and handle length controls its influence.

`Tools > Paths` · **B**

1. In Design mode click for corners and click-drag for smooth points. Place anchors where the curve changes direction.
2. Drag a segment to bow it. Drag one handle independently for a corner or hold **Shift** to restore symmetry.
3. Hold **Cmd** (Windows/Linux **Ctrl**) and click a segment to insert a node. Add **Shift** and click a node to remove it.

![Corners · Tangent handles · Anchors](./assets/diagram.svg)

4. With an endpoint active, switch to Edit and click the first endpoint to close. In Design, **Shift**-click empty space for a separate component.
5. Use Move mode to shift a component. Rename the path in `Windows > Dockable Dialogs > Paths` to keep it identifiable in XCF.
