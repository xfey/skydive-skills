---
name: qgis-virtual-layers
title: "Virtual layers with SQLite and SpatiaLite queries"
description: "Expose a live SQL result with a stable feature ID, geometry column and CRS."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["SQLite", "SpatiaLite", "Virtual Layer", "Query", "Embedded layers"]
sources:
  - title: "QGIS 3.44 · Creating layers"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/create_layers.html#creating-virtual-layers"
---

# Virtual layers with SQLite and SpatiaLite queries

A virtual layer reads other sources through SQLite and SpatiaLite. Its query defines a read-only result.

1. Open **Layer → Add Layer → Add/Edit Virtual Layer**. Reference a loaded layer by its quoted name or import a definition into **Embedded layers** to decouple it from the layer tree.

2. In **Query**, adapt `SELECT id, ST_Centroid(geometry) AS geom FROM "polygons" WHERE id IS NOT NULL` to the source names. Use **Test** before adding the layer.

![Geometry through a query](./assets/controls.svg)

3. A spatial SQL function reads the coordinates of its input geometry. For distance thresholds, transform both geometries into the same suitable projected CRS before comparing.

4. Use a unique integer result column for **Unique identifier column**. If detection fails, specify `geom`, point geometry and the input CRS. A centroid keeps the source coordinate system.

5. A join can repeat IDs, so choose a key unique after joining. For grouped counts without a spatial column choose **No geometry**. Export the query result to freeze an editable copy.
