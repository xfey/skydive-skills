---
name: tableau-axis-ranges
title: "Fixed, independent and parameter-driven axes"
description: "Control scale, tick intervals and interactive limits without removing records from calculations."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Edit Axis", "Tick Marks", "Dynamic Axis Range"]
sources:
  - title: "Tableau · Edit Axes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/formatting_editaxes.htm"
  - title: "Tableau · Use Dynamic Axis Ranges"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dynamic_axis_ranges.htm"
  - title: "Tableau · Use Dynamic Axis Titles"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dynamic_axis_titles.htm"
---

# Fixed, independent and parameter-driven axes

Axis limits define a viewport. Cropping the axis leaves a moving calculation’s earlier inputs available.

1. Double-click a continuous axis or choose **Edit Axis**. Use a uniform range to compare panes directly, independent ranges to show each pane’s variation, or fixed endpoints for stable scales.

2. Set **Include zero** when bar length is measured from zero. On **Tick Marks** choose **Fixed** and specify the origin and interval. **Reversed** changes direction.

![Uniform · Independent · Custom](./assets/controls.svg)

3. For a dynamic range choose **Custom** and bind either endpoint to a compatible numeric or date parameter. Reuse the parameters on other sheets to coordinate their bounds.

4. In 2025.3 and later choose **Update on interaction** for range endpoints to derive them from an area selection. Dynamic ranges do not update inside stories.
