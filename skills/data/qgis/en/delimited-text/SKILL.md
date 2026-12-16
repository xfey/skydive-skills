---
name: qgis-delimited-text
title: "Delimited text geometry from XY columns or WKT"
description: "Parse CSV fields, set coordinate order and distinguish a live text source from an editable copy."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Point coordinates", "WKT", "Attribute table", "Add Delimited Text Layer", "Detect field types"]
sources:
  - title: "QGIS 3.44 · Opening data"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/opening_data.html#importing-a-delimited-text-file"
---

# Delimited text geometry from XY columns or WKT

Separators split records into fields before the geometry reader sees them.

1. Open **Layer → Add Layer → Add Delimited Text Layer** with **⌘⇧T** (**Ctrl+Shift+T**). Match encoding, delimiter and header to the preview. Disable **Detect field types** to preserve leading zeros as text.

2. For a comma-separated text identifier, keep the quote character consistent with the file. A stray comma outside quotes shifts the subsequent X and Y columns.

![Geometry definitions](./assets/controls.svg)

3. For **Point coordinates** set **X field** to longitude or easting and **Y field** to latitude or northing. Set **Geometry CRS** to the coordinate system of those numbers.

4. For **Well known text (WKT)** choose the geometry column. In comma-separated files enclose `LINESTRING(0 0,1 1)` in double quotes so it occupies one field.

5. Choose **No geometry (attribute only table)** for a join table. To edit imported features, right-click the layer and use **Export → Save Features As** to create a GeoPackage copy.
