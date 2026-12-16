---
name: qgis-crs-assignment
title: "Project CRS, layer CRS and reprojection"
description: "Distinguish on-the-fly display, reinterpretation of source coordinates and a transformed output layer."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Project CRS", "Set CRS of Layer(s)", "Reproject layer", "CRS", "Set Project CRS from Layer"]
sources:
  - title: "QGIS 3.44 · Coordinate reference systems"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html#layer-coordinate-reference-systems"
  - title: "QGIS 3.44 · Vector general algorithms"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeneral.html#reproject-layer"
---

# Project CRS, layer CRS and reprojection

A CRS tells QGIS what coordinate numbers mean. A coordinate operation converts those numbers between systems.

1. Click the status bar CRS or use **Project → Properties → CRS**. Choose the canvas CRS. Layers with known source systems transform on the fly while their stored vertices stay unchanged.

2. For missing or incorrect source metadata choose **Layer → Set CRS of Layer(s)** with **⌘⇧C** (**Ctrl+Shift+C**). Assign the known source CRS. Relabeling degrees as meters misplaces the layer.

![What changes with the CRS](./assets/controls.svg)

3. To match the canvas to a trusted layer choose **Layer → Set Project CRS from Layer**. Other layers adjust their display to this system.

4. For new vector coordinates search **Processing → Toolbox** for **Reproject layer**. Specify the destination CRS and output. For example, longitude 1° at latitude 0° becomes approximately 111319.49 m east in EPSG:3857.
