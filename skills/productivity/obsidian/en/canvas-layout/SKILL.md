---
name: obsidian-canvas-layout
title: "Canvas alignment, distribution, zoom and PNG export"
description: "Space selected cards, control snapping and export the full board or the visible region."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Canvas", "Align", "Zoom to selection", "Export as image"]
sources:
  - title: "Obsidian Help · Canvas"
    url: "https://help.obsidian.md/plugins/canvas"
  - title: "Obsidian Help · Hotkeys"
    url: "https://help.obsidian.md/hotkeys"
---

# Canvas alignment, distribution, zoom and PNG export

Alignment places edges on a common line. Distribution evens out the gaps between cards.

1. Enable `Settings > Core plugins > Canvas`. In a board drag a selection box or Shift-click to adjust the selection. Shift-drag to constrain movement to one axis. Drag with `⌥` (`Alt`) to duplicate the selection.

2. Open **Align** in the selection controls. Use **Align top** to share a top edge. For three or more cards use **Distribute horizontal spacing** or **Distribute vertical spacing**.

![Three ways to organize a selection](./assets/canvas-layout.svg)

3. Use **Arrange in a grid** to arrange a grid. In `Settings > Canvas` toggle **Snap to grid** for fixed intervals or **Snap to objects** for nearby edges.

4. Space-drag to pan. `Shift+2` invokes **Zoom to selection**, `Shift+1` invokes **Zoom to fit**. In **Export as image** choose **Full canvas** or **Viewport only** and raise **Zoom** for more pixels.
