---
name: inkscape-node-handles
title: "Handle locks and segment curvature"
description: "Lock handle length, constrain direction or rotate a pair together."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Node Tool", "Handle length", "Angle constraint", "Bézier"]
sources:
  - title: "Inkscape · Guide · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 source · node.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/node.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Handle locks and segment curvature

Lock handle length, constrain direction or rotate a pair together.

1. With **N**, enable Bézier handles on the controls bar. **Shift-drag** from a node to pull out a retracted handle. **Control-click** (**Ctrl+click**) a handle to retract it.

2. **⌥-drag** (**Alt+drag**) a handle to preserve length. **Control** (**Ctrl**) snaps its angle. Combine both to rotate in steps at a fixed radius.

![Handle locks and segment curvature · Fixed length · Paired rotation · Curve segment](./assets/controls.svg)

3. At a cusp with both handles extended, **Shift-drag** one handle to rotate both through the same angle and preserve their angular separation.

4. Drag a segment directly to bow it. Select its two endpoints and press **Shift+L** for a line or **Shift+U** to restore curve handles.
