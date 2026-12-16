---
name: sketch-border-settings
title: "Border placement, dashes and arrowheads"
description: "Control stroke extents, custom sides, corner joins and the direction of line endpoints."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Borders", "Dash", "Gap", "Points", "caps"]
sources:
  - title: "Borders"
    url: "https://www.sketch.com/docs/components-and-styles/styling/borders/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
---

# Border placement, dashes and arrowheads

In **Inspector → Style → Borders** add a row, set thickness and open the position menu. An open path only supports **Center**.

- On a 100-point rectangle a 4-point **Inside** border keeps the outer width 100. **Center** gives 104 and **Outside** gives 108.

- Use the sides menu → **Custom** on rectangular shapes, frames or images. Editing the path away from a rectangle restores a full border.

![Equal border widths inside, centered on and outside a reference edge](./assets/border-settings.svg)

- Click the **Borders** settings icon. Choose **Butt**, **Round** or **Projecting** caps for endpoints and **Miter**, **Round** or **Bevel** joins for corners.

- Set **Dash** and **Gap** for painted and empty lengths. Clear Gap to follow Dash. **Center on corners** adjusts spacing. Round cap plus Dash 0 makes dots with a positive Gap.

- For a line use the two **Points** menus for start and end arrows. Swap ends with **Layer → Path → Reverse Order**.
