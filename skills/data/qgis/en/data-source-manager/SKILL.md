---
name: qgis-data-source-manager
title: "Vector, raster and GeoPackage sources in Data Source Manager"
description: "Choose a provider, open file sublayers and reuse database connections in Browser."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Vector", "Raster", "GeoPackage", "Data Source Manager", "File"]
sources:
  - title: "QGIS 3.44 · Opening data"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/opening_data.html#provider-based-loading-tools"
  - title: "QGIS 3.44 · Browser panel"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/browser.html"
---

# Vector, raster and GeoPackage sources in Data Source Manager

A file can contain several independent layers. Each added layer keeps a reference to its source.

1. Open **Layer → Data Source Manager** with **⌘L** (**Ctrl+L**). On **Vector** choose **File**, browse to the dataset and click **Add**. Select the required tables if prompted.

2. For a grid use **Raster** or **⌘⇧R** (**Ctrl+Shift+R**). A multiband image normally loads as one layer. A container can prompt for individual subdatasets.

![What becomes a layer](./assets/controls.svg)

3. On **GeoPackage** choose **New**, select an existing `.gpkg`, then **Connect**. Select tables to add. Geometry columns distinguish spatial tables from attribute-only tables.

4. In **View → Panels → Browser**, expand the connection or the file itself. Drag individual children into **Layers** to reuse the same source without copying it.
