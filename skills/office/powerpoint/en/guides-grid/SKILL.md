---
name: powerpoint-guides-grid
title: "Drawing guides, grid spacing and temporary snap overrides"
description: "Set recurring margins with guides and distinguish grid increments from object-to-object snap cues."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Guides, Gridlines, Smart Guides, Snap to Grid]
sources:
  - title: "Use keyboard shortcuts to create PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
  - title: "Adding More Guides in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/interface/2016-mac/adding-more-guides.html"
  - title: "Gridlines in PowerPoint 365 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/interface/365/gridlines.html"
---

# Drawing guides, grid spacing and temporary snap overrides

Toggle guides with ⌘⌥⌃G (Windows Alt+F9) and gridlines with Shift+F9. Enable **Ruler** under **View**. On Mac use `View > Guides` for static or dynamic guides (Windows `View > Show > Guides` and **Gridlines**). Ruler zero marks the center.

1. Drag a guide to read its offset. Duplicate by holding ⌘ while dragging (Windows Ctrl), or right-click the canvas and add a horizontal or vertical guide.

2. For width W and side margin m, place vertical guides at ±(W/2 − m). Drag a guide off the slide to remove it.

![Margin (±(W/2 − m)) · Grid step (Δx) · Smart Guides (Equal gaps)](./assets/guides-grid.svg)

3. On Windows open the **Show** dialog launcher. **Grid and Guides > Spacing** sets the grid step. **Snap objects to grid** works even when the grid is hidden. Hold Alt while dragging to bypass it.

4. Dynamic or **Smart Guides** appear while dragging past matching centers, edges or equal gaps. Static guides stay in place. Neither appears during a slide show.
