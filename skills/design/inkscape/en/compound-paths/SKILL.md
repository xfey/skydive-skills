---
name: inkscape-compound-paths
title: "Combine, Break Apart and Split Path"
description: "Separate islands while deciding whether enclosed holes should stay attached."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Combine", "Break Apart", "Split Path", "Subpaths"]
sources:
  - title: "Inkscape · Guide · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Combine, Break Apart and Split Path

Separate islands while deciding whether enclosed holes should stay attached.

1. **Path → Combine** (**⌘K**, **Ctrl+K**) collects subpaths into one styled path. Overlapping outlines remain available to the Node Tool.

2. Nested contours may form holes according to orientation and fill rule. Inspect the subpaths with **N** before separating them.

![Combine, Break Apart and Split Path · Compound path · Break Apart · Split Path](./assets/controls.svg)

3. **Path → Break Apart** (**⇧⌘K**, **Ctrl+Shift+K**) makes each subpath independent. Former holes can become filled objects above the outer shapes.

4. Use **Path → Split Path** (**⇧⌥⌘K**, **Ctrl+Shift+Alt+K**) to separate disconnected components while retaining the holes belonging to each.
