---
name: powertoys-zones-grid
title: "Split and merge a FancyZones grid"
description: "Build proportional rows and columns with draggable dividers and keyboard controls."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Layout editor", "Grid"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Split and merge a FancyZones grid

Build proportional rows and columns with draggable dividers and keyboard controls.

1. Open **PowerToys Settings > FancyZones > Open layout editor** or press `` Win+Shift+` ``. Select the target display.

2. Choose **Create new layout > Grid**. The three starting columns scale with the work area. Click inside a zone to split along the guide.

3. Hold **Shift** to rotate the cut before clicking. Drag the divider handle to redistribute space between neighbors.

![Grid — 3 columns → Split — Shift rotates → Merge — Drag across](./assets/diagram.svg)

4. Drag across several cells, release and choose **Merge**. To remove one cell, include its neighbor in the selection.

5. For keyboard editing, press **Ctrl+Tab**, then **Tab** to a zone and use **S** or **Shift+S**. On a divider, arrows move it and **Delete** joins adjacent zones. Save the layout.
