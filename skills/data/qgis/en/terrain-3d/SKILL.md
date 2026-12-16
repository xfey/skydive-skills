---
name: qgis-terrain-3d
title: "3D map terrain and vector extrusion"
description: "Render a raster DEM as terrain and control how extruded polygon bases attach to it."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["DEM", "Altitude clamping", "Extrusion", "New 3D Map View", "Terrain"]
sources:
  - title: "QGIS 3.44 · 3D map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/3d_map_view.html#terrain"
  - title: "QGIS 3.44 · 3D symbols"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/3d_symbols.html#polygon-layers"
---

# 3D map terrain and vector extrusion

Terrain elevation sets the ground surface. Vector clamping sets the base of each feature and extrusion adds height above it.

1. With a projected project CRS open **View → 3D Map Views → New 3D Map View** using **⌘⌥M** (**Ctrl+Alt+M**). Open **Configure → Terrain** on the 3D toolbar.

2. Choose **DEM (Raster Layer)** and the elevation band source. Start with **Vertical scale** at 1 for matched units. Increase it to exaggerate relief. Terrain shading adds directional light.

![Ground, base and extrusion](./assets/controls.svg)

3. In polygon **Layer Properties → 3D View** choose **Single Symbol**. Under **Altitude clamping**, terrain uses the ground, relative adds geometry Z to it and absolute uses the feature elevation independently.

4. Set **Extrusion** to a fixed height or bind a numeric height field with a data defined override. Centroid binding samples ground once per feature. Vertex binding follows changes along its footprint.
