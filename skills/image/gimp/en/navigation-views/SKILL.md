---
name: gimp-navigation-views
title: "Independent views and navigation"
description: "Keep a full composition visible while working on individual pixels."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["New View", "Zoom", "Navigation", "Dot for Dot", "Workspace"]
sources:
  - title: "GIMP 3.0 — New View"
    url: "https://docs.gimp.org/3.0/en/gimp-view-new.html"
  - title: "GIMP 3.0 — Navigation Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-navigation-dialog.html"
---

# Independent views and navigation

Two views share one image, undo history and layer stack. Their magnifications can differ.

`View > New View`

1. Set one window to fit the canvas and the other to **100%** or higher.
2. Turn on `View > Dot for Dot` for a pixel-based display scale. Print resolution otherwise influences physical display size.
3. Open `Windows > Dockable Dialogs > Navigation`. Drag the preview rectangle to pan the active view.

![Full canvas · Detail · Viewport](./assets/diagram.svg)

4. Use the zoom field in the status bar for an exact percentage. Hold the middle mouse button and drag for temporary panning.
5. Use `Image > Duplicate` for independent edits. Changes to a shared view immediately appear in the other window.
