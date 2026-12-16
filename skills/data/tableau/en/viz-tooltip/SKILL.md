---
name: tableau-viz-tooltip
title: "Viz in Tooltip size and filter fields"
description: "Embed a target worksheet in a tooltip and control the dimensions passed by each hovered mark."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Viz in Tooltip", "Insert Sheets", "All Fields"]
sources:
  - title: "Tableau · Create Views in Tooltips (Viz in Tooltip)"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viz_in_tooltip.htm"
  - title: "Tableau · Control the Appearance of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties.htm"
---

# Viz in Tooltip size and filter fields

Viz in Tooltip renders a filtered image of another sheet. A compact target can show detail without occupying dashboard space.

1. Create a target sheet at the desired detail level. On the source sheet open **Marks → Tooltip → Insert → Sheets** and select that target.

2. Keep the generated sheet token intact. Edit `maxwidth` and `maxheight` inside it to change the default 300 × 300 px limit. Adjust the target’s fit for its small viewport.

![Hover · Filter field · Target sheet](./assets/controls.svg)

3. The default **All Fields** passes applicable view dimensions at the mark’s finest detail. Fields only on **Filters** do not supply mark-level keys.

4. For sheets sharing a source, use **Insert** inside `filter` to pass only the parent dimension. Children of the same parent then share a breakdown. Across sources use **All Fields** with matching aliases.
