---
name: tableau-zone-visibility
title: "Dynamic Zone Visibility and sheet swapping"
description: "Switch entire sheets or containers with complementary Boolean fields and a single parameter."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Control visibility using value", "Boolean", "Sheet swap"]
sources:
  - title: "Tableau · Use Dynamic Zone Visibility"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dynamic_zone_visibility.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
  - title: "Tableau · Parameter Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_parameters.htm"
  - title: "Tableau · Size and Lay Out Your Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_organize_floatingandtiled.htm"
---

# Dynamic Zone Visibility and sheet swapping

A visibility field must return one Boolean value independent of the view. A Boolean parameter can directly control one zone.

1. Create a string parameter `[Mode]` listing `A` and `B`. Create the calculations `[Mode] = 'A'` and `[Mode] = 'B'`. Place each on **Detail** in its respective sheet to expose the fields.

2. Place the sheets in one tiled container. Select the first sheet, open **Layout → Control visibility using value** and choose the first calculation. Assign the other calculation to the second sheet.

![Mode · A selected · B selected](./assets/controls.svg)

3. Show the parameter outside both zones. A True zone appears and the False zone releases its tiled space. Target a parent container to switch a sheet and its legend together.

4. For mark-driven switching use **Dashboard → Actions → Add Action → Change Parameter**. Pass a single matching key and keep the current value on clear to retain the chosen view.
