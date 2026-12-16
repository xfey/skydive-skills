---
name: figma-route-strokes
title: "Dashed strokes, caps and Variable width"
description: "Set dash rhythm, adjust cap geometry and taper a solid stroke with width points."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [dashed stroke, variable width, taper, caps]
sources:
  - title: "Apply and adjust stroke properties"
    url: "https://help.figma.com/hc/en-us/articles/360049283914-Apply-and-adjust-stroke-properties"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
---

# Dashed strokes, caps and Variable width

Width profiles require an unbranched path without dashed or dynamic stroke styling.

- **Stroke → Advanced stroke settings → Basic → Dashed** exposes **Dash** and **Gap** in pixels. **Custom** accepts alternating dash and gap lengths.

- **Dash cap** determines the ends. **None** stops at the specified length. **Round** and **Square** extend each end by half the stroke weight.

- For dots, set **Dash 1 px**, **Round** and a gap larger than the stroke weight. Increase **Gap** to separate neighboring caps.

![Three treatments for the same curve with a wider midpoint on the last](./assets/route-strokes.svg)

- For tapering, select a solid stroke, press **Enter** and choose **Variable width**. Click to add a width point. Drag its handles or enter the width numerically.

- Drag the point along the path to move the transition. **Delete** removes a width point. For branching paths, duplicate first and use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Split vector**.
