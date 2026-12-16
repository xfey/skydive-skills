---
name: tableau-spatial-functions
title: "Points, connecting lines, buffers and distances"
description: "Build spatial fields from coordinates and distinguish numeric distance from buffer geometry."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["MAKEPOINT", "MAKELINE", "BUFFER", "DISTANCE"]
sources:
  - title: "Tableau · Spatial Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_spatial.htm"
  - title: "Tableau · Create Geographic Layers for Maps"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_marks_layers.htm"
  - title: "Tableau · Get Started with Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_create.htm"
---

# Points, connecting lines, buffers and distances

A spatial calculation returns geometry for a map or a scalar for labels and filters.

1. Use **Analysis → Create Calculated Field**. Define `[P]` as `MAKEPOINT([Lat],[Lon])` using latitude first in decimal degrees. Build `[Q]` from the second coordinate pair.

2. Map `MAKELINE([P],[Q])` and add a pair identifier to **Detail**. It joins endpoints directly without tracing a street network.

![MAKEPOINT · MAKELINE · BUFFER](./assets/controls.svg)

3. Use `DISTANCE([P],[Q],'km')` for a numeric label or compare it with a positive numeric parameter `[Radius]` to filter by distance.

4. `BUFFER([P],[Radius],'km')` produces a polygon. Drag it to **Add a Marks Layer**, move it below the points and lower opacity to reveal overlaps.
