---
name: tableau-marks-encoding
title: "Marks card channels and level of detail"
description: "Control mark count, appearance and drawing order with the channels available for each mark type."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Marks", "Detail", "Path", "Angle", "Shape"]
sources:
  - title: "Tableau · Change the Type of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_marktypes.htm"
  - title: "Tableau · Control the Appearance of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties.htm"
  - title: "Tableau · Keyboard Shortcuts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/shortcut.htm"
---

# Marks card channels and level of detail

**Automatic** responds to the shelves. Selecting a type on **Marks** exposes channels specific to its geometry.

1. Place a dimension on **Detail** with `⌥⇧L` (Windows `Alt+Shift+L`) to split aggregates without adding headers. Place a measure on **Size** to vary magnitude.

2. **Color** assigns discrete swatches or a continuous scale. With **Shape**, place a category on the shape icon to distinguish members by symbol.

![Detail + Size · Path · Angle + Color](./assets/controls.svg)

3. For **Line** or **Polygon** use **Path** for vertex order and **Detail** for separate paths. **Pie** uses a measure on **Angle** and a dimension on **Color** to split slices.

4. Drop visible values on **Label** (**Text** for text marks). Put supplementary measures on **Tooltip** and use **Insert** to place their dynamic values in the text.
