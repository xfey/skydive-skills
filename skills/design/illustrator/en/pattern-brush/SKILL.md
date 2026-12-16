---
name: illustrator-pattern-brush
title: "Wrap a Pattern Brush around frame corners"
description: "Define side and corner artwork, then distribute complete repeats along a frame."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Pattern Brush, corner tiles, border, spacing]
sources:
  - title: "Create brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "Brushes panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "Modify brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# Wrap a Pattern Brush around frame corners

A diamond border needs a repeat along each side and a separate solution for the 90° turns.

1. Center one diamond on a horizontal rail. End the rail exactly at the tile edges at the same height. Expand any brush strokes used in the motif.
2. Select the unit and choose `Window > Brushes`, **New Brush > Pattern Brush**. Check the **Side Tile** preview and start with **Spacing 0%**.

![From a single tile to a border · Side tile with matching ends · Repeats meet at the rail](./assets/setup.svg)

3. Open the outer corner tile menu and try **Auto-Centered**. For an inset corner also set the inner corner tile. Preview on a frame with a notch.
4. Compare **Stretch to Fit** with **Add Space to Fit**. Stretch keeps the rail joined. Added space preserves the diamond proportions but can break the rail.
5. Apply at **1 pt** before changing weight. For one frame only, select the path and use **Options of Selected Object** in **Brushes** to adjust scale.

![Fit the motif around a corner · Outer and inner turns · Added space separates the rail](./assets/result.svg)
