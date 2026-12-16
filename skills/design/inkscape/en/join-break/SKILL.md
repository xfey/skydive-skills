---
name: inkscape-join-break
title: "Join endpoints, bridge gaps and break nodes"
description: "Distinguish merging two nodes from adding a segment between them."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Node Tool", "Join nodes", "Break nodes", "New segment"]
sources:
  - title: "Inkscape · Guide · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 source · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Join endpoints, bridge gaps and break nodes

Distinguish merging two nodes from adding a segment between them.

1. With **Node Tool (N)** select two open endpoints. If paths are separate objects, **Path → Combine** (**⌘K**, **Ctrl+K**) places their subpaths in one path.

2. **Shift+J** joins the two endpoints into a single node. Separated endpoints normally meet midway and adjacent segments move.

![Join endpoints, bridge gaps and break nodes · Two endpoints · Merge nodes · Bridge segment](./assets/controls.svg)

3. **⌥J** (**Alt+J**) inserts a connecting segment and preserves both endpoint positions. Joining the two ends of one subpath closes it.

4. **Shift+B** splits an interior node into coincident endpoints. Drag one away to expose the break. Use **Path → Break Apart** to make disconnected subpaths independent objects.
