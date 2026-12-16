---
name: inkscape-clip-group
title: "Self-clipping groups"
description: "Keep a visible boundary object inside a group that clips later additions."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Set Clip Group", "Layers and Objects", "Clip path", "Group"]
sources:
  - title: "Inkscape · Guide · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 source · selection-chemistry.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/selection-chemistry.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Self-clipping groups

Keep a visible boundary object inside a group that clips later additions.

1. Select the shapes that should define the boundary. Right-click and choose **Set Clip Group**. The selected geometry becomes an inner group referenced by the outer clip.

2. Open **Layer → Layers and Objects** (**⇧⌘L**, **Ctrl+Shift+L**) and expand the outer group to locate the inner boundary group.

![Self-clipping groups · Boundary group · Sibling content · Clipped group](./assets/controls.svg)

3. Drag new content into the outer group alongside the inner group. It is cropped to the boundary without extending it.

4. Edit a shape inside the boundary group to change both its visible paint and the clip. Putting artwork inside that inner group also changes the clipping silhouette.
