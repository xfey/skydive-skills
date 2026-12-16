---
name: illustrator-pattern-brush
title: "Pattern Brush: tile roles, corner generation and fit modes"
description: "Pattern Brush repeats side tiles along a path and uses separate tiles for corners and open ends."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Pattern Brush, corner tiles, side tiles, spacing]
sources:
  - title: "Create brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "Brushes panel overview"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "Modify brushes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# Pattern Brush: tile roles, corner generation and fit modes

Each segment must accommodate a whole number of repeats. Fit settings distribute the remaining length.

1. **Create a side tile.** Align the artwork at both tile edges. Select it and choose `Window > Brushes` (**F5**) > **New Brush > Pattern Brush**. Start with **Spacing 0%** to test continuity.
2. **Assign slots.** The side tile repeats on segments. Outer and inner corner tiles handle convex and concave turns. Start and end tiles appear only on open paths.

![Side tile alignment · Side tile with matching ends · Continuous join at 0% spacing](./assets/setup.svg)

3. **Generate corners.** Open a corner tile menu and try **Auto-Centered**. For a specific join, save custom corner artwork as a pattern swatch and select it from the tile menu.
4. **Fit repeats.** **Stretch to Fit** changes tile length to meet the corners. **Add Space to Fit** preserves proportions but separates tiles. **Approximate Path** adjusts the brush’s route to fit complete tiles.
5. **Adjust scope.** Apply the brush to a selected path. Use **Options of Selected Object** for local scaling. Double-click the brush to revise its definition. `Object > Expand Appearance` converts repeats to paths.

![Corner tiles and spacing · Outer and inner turns · Added space opens the joins](./assets/result.svg)
