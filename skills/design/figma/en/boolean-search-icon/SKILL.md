---
name: figma-boolean-search-icon
title: "A pixel-aligned search icon from boolean shapes"
description: "Cut a concentric ring, outline a round handle, and flatten a copy to a single SVG-ready path."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Boolean operations, Subtract selection, Outline stroke, Flatten, SVG, icon design]
sources:
  - title: "Boolean operations"
    url: "https://help.figma.com/hc/en-us/articles/360039957534-Boolean-operations"
  - title: "Convert strokes to vector paths"
    url: "https://help.figma.com/hc/en-us/articles/33052305733015-Convert-strokes-to-vector-paths"
  - title: "Flatten layers"
    url: "https://help.figma.com/hc/en-us/articles/30101373312279-Flatten-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# A pixel-aligned search icon from boolean shapes

Build the lens from filled circles so its two-pixel wall stays concentric. Keep the **24 × 24** frame as the export boundary.

1. In the frame place a **16 × 16** filled circle at **X 2, Y 2**. Center a **12 × 12** filled circle above it at **X 4, Y 4**. Remove both strokes. Select both and choose `Boolean operations > Subtract selection` or **Option+Shift+S** (Windows **Alt+Shift+S**).
2. The upper circle cuts the lower one. Expand the boolean group in `Layers` to adjust the inner circle. Both centers should remain at **10, 10**.

![Aligned circles form a ring with a transparent center and a two-pixel wall](./assets/subtract.svg)

3. With the Pen tool (**P**) draw a diagonal from **(15, 15)** to **(21, 21)**. Set **Stroke 2**, centered, with **Round** caps. Right-click the handle and choose `Outline stroke` or press **Option+Cmd+O** (Windows **Ctrl+Alt+O**).
4. Select the outlined handle and ring. Apply `Union selection` with **Option+Shift+U** (Windows **Alt+Shift+U**). The handle starts inside the ring wall so the paths overlap.
5. Duplicate the frame with **Cmd+D** (Windows **Ctrl+D**). In the copy select only the union, right-click `Flatten` or press **Option+Shift+F** (Windows **Alt+Shift+F**). Select the enclosing frame to retain padding. Set `Export > + > SVG`, then run `Export` in Quick Actions **Cmd+K** (Windows **Ctrl+K**).

![Outlined handle joins the lens before flattening the export copy](./assets/union.svg)
