---
name: inkscape-canvas-views
title: "Canvas inspection and split views"
description: "Compare geometry with rendered paint while retaining the same zoom and document."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Zoom", "Outline Overlay", "Split Mode", "X-Ray"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Canvas inspection and split views

Compare geometry with rendered paint while retaining the same zoom and document.

1. With the canvas focused, press **3** to fit the selection, **4** for the drawing or **5** for the current page. Press the grave accent key to return to the previous zoom.

2. Drag with the middle mouse button to pan. When spacebar panning is enabled, **Space** plus mouse movement also pans. Hold **Q** for a temporary close view and release to restore the framing.

![Canvas inspection and split views · Rendered view · Outline overlay · Split view](./assets/controls.svg)

3. Use **View → Display Mode → Outline Overlay** to see hidden edges. **No Filters** bypasses expensive rendering while retaining the filter definitions.

4. Toggle **View → Split Mode → Split** with **⌘6** (**Ctrl+6**). Drag the divider to compare both sides. **⌥6** (**Alt+6**) switches to the movable X-Ray view.
