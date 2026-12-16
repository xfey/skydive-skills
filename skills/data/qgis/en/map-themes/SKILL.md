---
name: qgis-map-themes
title: "Map themes and synchronized map views"
description: "Reuse named layer styles and compare themes at linked centers or scales."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Map theme", "Main map", "New Map View", "Layers", "Styles"]
sources:
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#configuring-map-themes"
  - title: "QGIS 3.44 · Map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/map_view.html"
---

# Map themes and synchronized map views

A theme stores visibility and references to style names. Editing a shared named style changes every theme that uses it.

1. In **Layers** set visibility and legend class checks. Right-click the layer and use **Styles** to create separate named styles for different appearances.

2. Choose **Manage Map Themes → Add Theme**. To revise a stored combination use the replace command in the same menu after adjusting the tree.

![Two views of the same layers](./assets/controls.svg)

3. **View → New Map View** with **⌘M** (**Ctrl+M**) creates another canvas. Choose a theme in its toolbar. With no theme assigned the view follows the layer tree.

4. Under the view settings enable **Synchronize view center with main map** to link pans. **Synchronize scale** links zoom separately. A factor of 1 keeps scales equal.
