---
name: qgis-split-merge
title: "Split Features, Split Parts and merge attributes"
description: "Control whether a cut creates records or multipart geometry and resolve attributes when merging."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Split Features", "Split Parts", "Merge Selected Features", "Toggle Editing", "Edit Geometry"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#split-features"
---

# Split Features, Split Parts and merge attributes

One feature has one attribute row even when its geometry contains several parts.

1. Enable **Layer → Toggle Editing**. Under **Edit → Edit Geometry** choose **Split Features**. Draw a cut through the target and right-click to finish. A selection restricts splitting to those features.

2. Each resulting feature gets a row. Field split policies can duplicate values or distribute numeric totals. Use **Split Parts** on multipart-capable storage to keep pieces in the original row.

![Geometry pieces and record counts](./assets/controls.svg)

3. For a polyline, activate **Split Parts** and snap to an existing vertex. One click there makes two parts of the same feature without drawing a cutting line.

4. Select several features and choose **Merge Selected Features**. Pick a source value or aggregation per field in the merge dialog. Disjoint pieces require multipart support.

5. For matching field values with unchanged boundaries use **Edit → Edit Attributes → Merge Attributes of Selected Features**. The selected rows remain separate.
