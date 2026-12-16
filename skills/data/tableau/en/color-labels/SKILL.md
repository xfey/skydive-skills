---
name: tableau-color-labels
title: "Color scale bounds and selective mark labels"
description: "Anchor a diverging palette and label only endpoints, extrema or selected marks."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Edit Colors", "Palette", "Mark labels"]
sources:
  - title: "Tableau · Color Palettes and Effects"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties_color.htm"
  - title: "Tableau · Show and Hide Mark Labels"
    url: "https://help.tableau.com/current/pro/desktop/en-us/annotations_marklabels_showhideworksheet.htm"
  - title: "Tableau · Control the Appearance of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties.htm"
---

# Color scale bounds and selective mark labels

A stable center gives the same meaning to color on either side of a threshold. Labels can carry exact values selectively.

1. On **Marks → Color → Edit Colors**, select a discrete member and swatch, or use **Assign Palette** to remap the entire list.

2. For a continuous measure choose a diverging palette. Under **Advanced** set **Center** to 0 for signed changes and fix start and end to equal magnitudes for symmetric scaling.

![Center = 0 · Stepped Color · Line Ends](./assets/controls.svg)

3. Enable **Stepped Color** to divide the range into intervals. **Use Full Color Range** stretches each side independently when the bounds are asymmetric.

4. Open **Label → Show mark labels**. Choose **Line Ends** or **Min/Max**. Right-click an individual mark and use **Mark Label → Always Show** to pin an exception.
