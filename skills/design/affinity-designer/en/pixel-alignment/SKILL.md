---
name: affinity-designer-pixel-alignment
title: "Pixel alignment and whole-pixel moves"
description: "Choose between landing on integer coordinates and preserving a fractional offset."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Start", "Force Pixel Alignment", "Move By Whole Pixels", "Snapping"]
sources:
  - title: "Affinity Designer 2 · Force Pixel Alignment"
    url: "https://affinity.help/designer2/en-US.lproj/pages/DesignAids/pixelAlign.html"
  - title: "Affinity Designer 2 · Snapping"
    url: "https://affinity.help/designer2/en-US.lproj/pages/DesignAids/snapping.html"
  - title: "Affinity Designer 2 · Viewing"
    url: "https://affinity.help/designer2/en-US.lproj/pages/GetStarted/view.html"
---

# Pixel alignment and whole-pixel moves

Choose between landing on integer coordinates and preserving a fractional offset.

1. Enable **Force Pixel Alignment** on the toolbar. Leave **Move By Whole Pixels** off to bring moved objects, nodes and handles onto the pixel grid.

2. For an edge at **X = 2.25 px**, dragging near 5 px can land at **5.00 px**. Realigning fractional bounds may also slightly alter dimensions.

![Pixel alignment and whole-pixel moves · Start · Force Pixel Alignment · Move By Whole Pixels](./assets/controls.svg)

3. With alignment active, enable **Move By Whole Pixels** to quantize the displacement. A **+3 px** move ends at **5.25 px**, preserving the original fraction.

4. In **Snapping**, disable fractional guide or object targets that can override pixel alignment. **Snap to grid** is unavailable while pixel alignment is active. Zoom in with **View > View Mode > Pixel** to inspect the rendered edge.
