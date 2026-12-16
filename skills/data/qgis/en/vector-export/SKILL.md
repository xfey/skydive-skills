---
name: qgis-vector-export
title: "Save Features As and package GeoPackage layers"
description: "Export a layer subset with a new schema or package several vector layers and styles together."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Selection", "Save Features As", "Package layers", "Layer name", "Save Selected Features As"]
sources:
  - title: "QGIS 3.44 · Creating layers"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/create_layers.html#creating-new-layers-from-an-existing-layer"
  - title: "QGIS 3.44 · Database algorithms"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/database.html#package-layers"
---

# Save Features As and package GeoPackage layers

Vector export writes new data. Saving the QGIS project records references to those datasets.

1. Right-click the layer and choose **Export → Save Features As**. Choose a format and path, plus a distinct **Layer name** for a GeoPackage table. Use **Save Selected Features As** for just the selection.

2. Set the output CRS to transform coordinates. Choose fields to include and their export names. For an existing GeoPackage distinguish replacing one table from replacing the entire file.

![From layer selection to file](./assets/controls.svg)

3. In **Processing → Toolbox** run **Package layers** for several vector inputs. Choose the destination `.gpkg` and enable **Save layer styles into GeoPackage** to include style definitions.

4. With **Save only selected features** enabled, layers with a selection export that subset. Layers without a selection still export all features. Expand the resulting package in **Browser** to load individual tables.
