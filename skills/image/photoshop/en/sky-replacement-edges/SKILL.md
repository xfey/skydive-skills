---
name: photoshop-sky-replacement-edges
title: "Sky Replacement edge refinement and foreground matching"
description: "Separate boundary placement, edge lighting and foreground color adaptation in the Sky Replacement dialog."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Sky Replacement, Sky Brush, Edge Lighting, halos]
sources:
  - title: "Replace sky in images with Sky Replacement in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/replace-the-sky-in-images.html"
  - title: "Sky Replacement in Photoshop- fixing edges with Sky Brush - PhotoshopCAFE"
    url: "https://photoshopcafe.com/sky-replacement-in-photoshop-fixing-edges-with-sky-brush/"
---

# Sky Replacement edge refinement and foreground matching

Match the light direction before adjusting the mask. The larger the brightness difference between skies, the more visible residual edge pixels become.

1. Choose `Edit > Sky Replacement` or press **Cmd+F** (Windows **Ctrl+F**) and search for `Sky Replacement`. Use **Flip** to match light direction, **Sky Move** to place the horizon and **Scale** to resize the sky.
2. At **100%** use **Shift Edge** to move the boundary. **Fade Edge** widens the transition. Reduce it for crisp contours.
3. Use **Sky Brush** in plus mode to add coverage and minus to restore the foreground. Raise **Edge Lighting** gradually to restore contrast around fine detail and reduce halos.

![Skyline detail · Original sky, Old sky fringe, Refined edge](./assets/diagram.svg)

4. Match sky **Brightness** and **Temperature** first. Then use **Foreground Lighting** for contrast and **Color Adjustment** for reflected sky color.
5. **Output To > New Layers** preserves editable masks and adjustments. **Duplicate Layer** produces a merged copy.

![Edge controls · Boundary, Transition, Fine branches](./assets/settings.svg)

![Sky Replacement illustrated before and after](./assets/before-after.png)
