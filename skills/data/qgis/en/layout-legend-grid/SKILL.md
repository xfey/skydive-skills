---
name: qgis-layout-legend-grid
title: "Layout legend filtering, coordinate grids and frames"
description: "Choose which symbols enter the legend and annotate a map border in a chosen grid CRS."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Legend", "Auto update", "Grids", "Frame", "Draw Coordinates"]
sources:
  - title: "QGIS 3.44 · Layout legend"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_legend.html"
  - title: "QGIS 3.44 · Layout map item"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_map.html#grids"
---

# Layout legend filtering, coordinate grids and frames

A legend follows map content through its linked map. A coordinate grid belongs to the map item itself.

1. In the layout use **Add Item → Add Legend**. Choose **Map** in **Item Properties**. Keep **Auto update** on to follow layer-tree changes or clear it to remove, rename and reorder entries locally.

2. For filtering by map content enable **Only show items inside linked maps**. During an atlas, the current-feature option restricts legend items further to the coverage polygon.

![Content filters and coordinate edges](./assets/controls.svg)

3. Select the map and use **Item Properties → Grids → + → Modify Grid**. Choose the grid CRS and X/Y intervals. A geographic grid uses degrees even over a projected map.

4. Under **Frame** choose ticks or **Zebra**. Enable **Draw Coordinates**, select the sides and precision, and reserve page margin for labels outside the frame.
