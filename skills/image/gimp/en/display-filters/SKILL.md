---
name: gimp-display-filters
title: "View-only clipping and color vision filters"
description: "Spot out-of-range float values and compare colors under simulated vision conditions."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Display Filters", "Original view", "Clip warning", "Color simulation", "Workspace"]
sources:
  - title: "GIMP 3.0 — Display Filters"
    url: "https://docs.gimp.org/3.0/en/gimp-display-filter-dialog.html"
  - title: "GIMP 3.0 — New View"
    url: "https://docs.gimp.org/3.0/en/gimp-view-new.html"
---

# View-only clipping and color vision filters

Display filters belong to a view. They affect the screen while leaving the exported image unchanged.

`View > Display Filters`

1. Use `View > New View` for a comparison window. Activate the window that should show the simulation.
2. Select **Clip Warning** on the left and use the right arrow to activate it. Click the active entry to reach its settings.
3. In floating point, mark shadows below 0 and highlights above 1 with distinct colors. Check individual corrections against these warnings.

![Original view · Clip warning · Color simulation](./assets/diagram.svg)

4. Add **Color Deficient Vision** and select a deficiency type. Check whether adjacent tones remain distinguishable when hue cues weaken.
5. Use the checkbox to bypass one simulation or the left arrow to remove it. For printer-specific warnings use ICC soft proofing instead.
