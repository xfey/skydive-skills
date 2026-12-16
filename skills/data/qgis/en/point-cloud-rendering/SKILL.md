---
name: qgis-point-cloud-rendering
title: "Point cloud classification, density and triangulation"
description: "Render point attributes or a triangulated surface and balance screen error against point density."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Classification", "Maximum error", "Triangulation", "Add Point Cloud Layer", "RGB"]
sources:
  - title: "QGIS 3.44 · Point clouds"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_point_clouds/point_clouds.html#symbology-properties"
  - title: "QGIS 3.44 · 3D map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/3d_map_view.html"
---

# Point cloud classification, density and triangulation

Point size changes the footprint of a drawn sample. Maximum error affects how densely QGIS requests samples.

1. Use **Layer → Add Layer → Add Point Cloud Layer** to load a supported LAS or LAZ source. After indexing, open **F7 → Symbology** and inspect the available point attributes.

2. Choose **Classification** to assign colors by class code and hide unwanted classes. Use **RGB** if color attributes exist or color by a numeric attribute such as Z to show a height gradient.

![Sampling density and surface edges](./assets/controls.svg)

3. Adjust **Point size** and **Maximum error** separately. Reducing the allowed gap draws more points. In **3D View** the **Point budget** caps the number of rendered points.

4. Enable **Render as a Surface (Triangulate)** to bridge samples. Limit triangle side lengths so gaps remain open instead of spanning distant groups of points.
