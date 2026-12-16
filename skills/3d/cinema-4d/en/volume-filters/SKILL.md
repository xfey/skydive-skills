---
name: cinema-4d-volume-filters
title: "SDF smoothing, dilation and surface extraction"
description: "Filter distance values to change corners and wall thickness before polygon conversion."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Volume Builder", "SDF", "Voxel Size", "SDF Smooth", "Dilate and Erode"]
sources:
  - title: "Cinema 4D 2026 · Volume Builder · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEBUILDER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Volume Filter · Filter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEFILTER-ID_VOLUMEFILTER_FILTERTAB.html"
  - title: "Cinema 4D 2026 · Volume Mesher · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMETOMESH-ID_OBJECTPROPERTIES.html"
---

# SDF smoothing, dilation and surface extraction

Filter distance values to change corners and wall thickness before polygon conversion.

- In **Volume Builder → Objects** add **SDF Smooth** above the combined sources. To round only one input put the filter and that source in a folder together.

- Increase **Iterations** one pass at a time. Repeated averaging rounds ridges but can close narrow grooves. The same voxel radius covers less distance after reducing Voxel Size.

![Voxel Size (Resolution) → SDF Smooth (Iterations) → Dilate and Erode (Offset)](./assets/controls.svg)

- **SDF Dilate and Erode** moves the boundary by Offset. Reverse its sign to switch between expansion and shrinkage. Leave enough interior and exterior voxel range for the displacement.

- On **Volume Mesher**, use the surface threshold to select the extracted level. Raise **Adaptive** to reduce polygons on flat areas. Lower it when silhouettes become faceted.
