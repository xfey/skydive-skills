---
name: photoshop-vanishing-point-wrap
title: "Vanishing Point planes, perspective grids and floating selections"
description: "Define linked planes, interpret grid colors and transform pasted pixels in perspective."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Vanishing Point, perspective, poster, mockup]
sources:
  - title: "Vanishing Point plane definition reference | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/define-perspective-planes-in-vanishing-point.html"
  - title: "Vanishing Point in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/vanishing-point-in-photoshop.html"
  - title: "How to combine layers in Perspective using Photoshop with Vanishing Point. - PhotoshopCAFE"
    url: "https://photoshopcafe.com/combine-layers-perspective-using-photoshop-vanishing-point/"
---

# Vanishing Point planes, perspective grids and floating selections

The grid defines the projection. A floating selection takes on the perspective of the plane beneath it and can span connected planes.

1. Select source pixels and use **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) for **Copy Merged**. In the destination add a blank pixel layer and deselect with **Cmd+D** (Windows **Ctrl+D**).
2. Choose `Filter > Vanishing Point` or search `Vanishing Point` with **Cmd+F** (Windows **Ctrl+F**). With **Create Plane (C)** click four corners in order. Fit the grid to long, straight reference edges.
3. Use **Edit Plane (V)** to adjust nodes. Red indicates an invalid plane, yellow an unlikely one and blue a valid grid. **Cmd-drag** (Windows **Ctrl-drag**) an edge midpoint to extend a perpendicular plane. Adjust **Angle** as needed.

![Linked planes · Base plane, Extend from edge, Shared projection](./assets/diagram.svg)

4. Press **Cmd+V** (Windows **Ctrl+V**) inside the filter. Drag the floating selection onto a plane and across the shared edge. Use **Transform** to scale or rotate it before deselecting.
5. Click **OK** to render onto the active layer. Reopening the filter recalls the grid, but the committed pixels are no longer a floating selection.

![Grid feedback · Red, Yellow, Blue](./assets/settings.svg)
