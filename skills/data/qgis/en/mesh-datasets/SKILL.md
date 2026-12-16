---
name: qgis-mesh-datasets
title: "Mesh scalar groups, vector arrows and time steps"
description: "Select mesh datasets for color and direction and synchronize them to a time window."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Scalar", "Vectors", "Temporal Controller", "Add Mesh Layer", "Datasets"]
sources:
  - title: "QGIS 3.44 · Mesh datasets"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_mesh/mesh.html#datasets"
  - title: "QGIS 3.44 · Map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/map_view.html#the-temporal-controller-panel"
---

# Mesh scalar groups, vector arrows and time steps

A mesh supplies vertices and faces. Dataset groups associate values with those elements and can vary in time.

1. Choose **Layer → Add Layer → Add Mesh Layer**. In **Layer Properties → Symbology → Datasets** use the icons beside each group to activate scalar or vector display. Check the units and data location.

2. For scalar display open **Contours** and assign the color ramp and limits. A vector group also supplies its magnitude as a scalar, so color can encode strength while arrows show direction.

![Independent channels on a mesh](./assets/controls.svg)

3. Under **Vectors** choose **Arrows** and set the length scaling. For continuous paths choose **Streamlines** and adjust seeding density. Display spacing changes the drawing density independently of mesh resolution.

4. For a time-dependent dataset enable temporal control and use **View → Panels → Temporal Controller** to advance by the data interval. Static dataset selection holds one timestamp for comparison.
