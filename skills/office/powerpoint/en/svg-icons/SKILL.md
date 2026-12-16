---
name: powerpoint-svg-icons
title: "SVG icons and editable shape conversion"
description: "Recolor a vector as a unit or convert its paths for separate fills and point editing."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Icons, SVG, Graphics Fill, Convert to Shape]
sources:
  - title: "Edit SVG images in Microsoft 365 | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/edit-svg-images-in-microsoft-365"
  - title: "Insert icons in Microsoft 365 | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365"
---

# SVG icons and editable shape conversion

Use `Insert > Icons` to search the library, or `Insert > Pictures` for a local SVG. Drag a corner with aspect ratio locked to preserve proportions at any scale.

1. On **Graphics Format**, **Graphics Fill** recolors the graphic as a unit. **Graphics Outline** changes strokes. A PNG instead opens **Picture Format** and has no vector paths.

2. Duplicate with ⌘D (Windows Ctrl+D). Choose **Convert to Shape** on the graphics tab or context menu. If the Mac build lacks this command, convert on Windows and reopen the saved presentation on Mac.

![Graphics Fill · Convert to Shape · Ungroup](./assets/svg-icons.svg)

3. Expand the group in **Selection Pane**, or use `Shape Format > Group > Ungroup` until the required path can be selected. A single compound path can still contain several islands.

4. Apply **Shape Fill** to a member or use **Edit Points**. Clipping, gradients and text may change during conversion. Keep the original SVG for another conversion.
