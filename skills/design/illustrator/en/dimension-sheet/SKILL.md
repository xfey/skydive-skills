---
name: illustrator-dimension-sheet
title: "Dimension tool: scale, projections, angles and radii"
description: "The Dimension tool uses drag direction to switch between aligned and projected lengths, interior and exterior angles, or radius and diameter."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Dimension, scale, diameter, Angular Dimension, technical drawing]
sources:
  - title: "Dimension tool options and settings"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/plot-and-measure/dimension-tool-options-and-settings.html"
  - title: "Plot the linear dimensions of objects"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/plot-and-measure/plot-linear-dimensions-of-objects.html"
  - title: "Plot the angular dimensions of objects"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/plot-and-measure/plot-angular-dimensions-of-objects.html"
  - title: "Plot radial dimensions of objects"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/plot-and-measure/plot-radial-dimensions-of-objects.html"
---

# Dimension tool: scale, projections, angles and radii

Scale sets the relationship between drawing and actual size. Precision controls rounding of the displayed measurement.

1. **Set defaults.** Double-click **Dimension** in the toolbar and set **Units**, **Scale** and **Precision**. At 1:10, a 5 mm drawing length represents 50 mm.
2. **Measure an edge.** Choose **Linear Dimension**. Hover until a pink guide appears. Drag parallel to the edge for its true length or turn the guide horizontal or vertical to project it.

![Measure the same sloped edge · Aligned length · 50.0 mm · Horizontal projection · 43.3 mm](./assets/setup.svg)

3. **Read projections.** For length L at angle θ to horizontal, the spans are **abs(L cos θ)** and **abs(L sin θ)**. At 50 mm and 30° they are 43.3 mm and 25 mm.
4. **Choose a direction.** With **Angular Dimension**, drag inward from the vertex for the interior angle, outward for the exterior. With **Radial Dimension** on a circle or circular arc, drag inward for diameter and outward for radius.
5. **Revise.** Drag an existing dimension with **Dimension** to reposition it. Select it with **V** to change settings in `Window > Properties`. Remeasure after distorting the source, as dimensions can become stale.

![Pick the dimension by drag direction · Drag into the interior angle · Diameter inward, radius outward](./assets/result.svg)
