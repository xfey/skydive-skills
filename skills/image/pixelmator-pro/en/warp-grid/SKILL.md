---
name: pixelmator-pro-warp-grid
title: "Warp groups, splits and distortion maps"
description: "Bend a layer with a custom grid or displace its pixels from a grayscale source."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Warp", "Distortion", "Displacement Map"]
sources:
  - title: "Warp a layer in Pixelmator Pro for Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/md49514rvgv2/mac"
  - title: "Distortion effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixrw43z36ln/mac"
---

# Warp groups, splits and distortion maps

1. With an Apple Creator Studio subscription, select a layer and choose `Edit > Warp`. Selecting a warp type puts the layer in a Warp group.

2. Drag **Bend** left for downward or right for upward curvature, or move a green handle. Cylinder omits Bend. Horizontal and Vertical shift the apparent near side.

3. For custom work choose `More > Split into Grid` below the canvas. Pick 3×3, 4×4 or 5×5 and move intersections. Add a horizontal or vertical split for local control.

![Grid / Local bend / Displacement](./assets/diagram.svg)

4. `More > Set Content Area` chooses the source area stretched into the warp. Click Done. Double-click the group’s top layer to resume editing.

5. For a texture-driven distortion press `F` and choose `Add Effect > Distortion > Displacement Map`. Supply a grayscale map. Angle sets direction and Amount sets displacement.

6. Increase Smoothness to soften changes in the map. For a localized radial deformation instead choose Bump, Pinch or Twirl, position the effect rope and adjust Radius.
