---
name: tableau-map-layers
title: "Map marks layers and dual-axis overlays"
description: "Overlay polygons and symbols, control selection by layer and compare the two-axis alternative."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Marks layers", "Layer Control", "Dual-axis map"]
sources:
  - title: "Tableau · Create Geographic Layers for Maps"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_marks_layers.htm"
  - title: "Tableau · Dual Axis (Layered) Maps"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_dualaxis.htm"
  - title: "Tableau · Assign Geographic Roles"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_geographicroles.htm"
  - title: "Tableau · Change the Type of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_marktypes.htm"
---

# Map marks layers and dual-axis overlays

Marks layers share one geographic viewport. Each layer has a separate mark type, detail and color.

1. Draw the area geometry first. Drag a second geographic field onto **Add a Marks Layer** at the upper left of the map. Choose **Circle** for point locations.

2. Reorder layer cards so points sit above polygons. Drop identifiers on the appropriate card’s **Detail**. Worksheet filters apply across the layers.

![Polygon · Point layer · Overlay](./assets/controls.svg)

3. Enable **Map → Map Options → Layer Control**. Toggle visibility or disable interaction on a background layer so a lasso selects foreground marks.

4. For a two-layer dual-axis map copy generated longitude on **Columns** with `⌘+Drag` (Windows `Ctrl+Drag`). Choose **Dual Axis** on the copy and style the two **Marks** cards independently.
