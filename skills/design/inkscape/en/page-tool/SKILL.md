---
name: inkscape-page-tool
title: "Multiple pages and content movement"
description: "Size, name and move independent page rectangles on a shared SVG canvas."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pages Tool", "Multiple pages", "Page label", "Move Objects with Page"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · page-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/page-toolbar.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Multiple pages and content movement

Size, name and move independent page rectangles on a shared SVG canvas.

1. Choose the **Pages Tool** in the toolbox. Drag in unused canvas space to add a custom page or use the new-page button for another page of the current size.

2. Click a page to activate it. Drag corner handles to resize or choose a format in the controls bar. Enter a label to identify the page in export lists.

![Multiple pages and content movement · New page · Resize page · Move with art](./assets/controls.svg)

3. Toggle **Move Objects with Page** before dragging a page. Turn it off to slide the page boundary over stationary artwork.

4. Use the page order controls to change output order independently of canvas position. Page boundaries can intersect objects because pages share one object tree.
