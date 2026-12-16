---
name: qgis-scratch-geopackage
title: "GeoPackage tables and temporary scratch layers"
description: "Define a geometry and field schema, then choose disk storage or an in-memory working layer."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Scratch layer", "Fields", "GeoPackage", "New GeoPackage Layer", "Geometry type"]
sources:
  - title: "QGIS 3.44 · Creating layers"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/create_layers.html#creating-new-vector-layers"
---

# GeoPackage tables and temporary scratch layers

A GeoPackage can hold multiple named tables. A scratch layer holds records in the running session.

1. Choose **Layer → Create Layer → New GeoPackage Layer** with **⌘⇧N** (**Ctrl+Shift+N**). Browse to a new or existing `.gpkg` and give the table a distinct name.

2. Choose **Geometry type** and CRS. Enable Z for elevation or M for measures if required. For each field choose a type and click **Add to Fields List** before confirming.

![Layer lifetime](./assets/controls.svg)

3. GeoPackage creates an integer primary key named `fid` by default. Use a separate identifier field when an external key needs to survive exports that regenerate feature IDs.

4. For temporary work choose **New Temporary Scratch Layer** with **⌘⌥V** (**Ctrl+Alt+V**). Set its geometry and CRS before pasting features or digitizing.

5. Right-click the scratch layer and choose **Make Permanent** to attach it to a file. Saving the project alone leaves scratch records in memory.
