---
name: qgis-elevation-profile
title: "Elevation profiles, capture tolerance and exports"
description: "Sample heights along a path and choose map coordinates or profile coordinates for export."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Capture curve", "Profile", "Export", "Elevation", "Elevation Profile"]
sources:
  - title: "QGIS 3.44 · Elevation profiles"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/elevation_profile.html"
---

# Elevation profiles, capture tolerance and exports

The horizontal profile axis measures distance along the captured curve. The vertical axis reports elevation.

1. In **Layer Properties → Elevation** configure the DEM or vector height source. Open **View → Elevation Profile** and enable the relevant layers in the profile tree.

2. Use **Capture Curve** to draw a path and right-click to finish. **Capture Curve From Feature** follows an existing line. The starting end determines distance zero.

![Path to profile coordinates](./assets/controls.svg)

3. Increase **Tolerance** to include nearby points in a corridor. **Lock Distance/Elevation Scales** keeps horizontal and vertical scales equal so screen slopes reflect the underlying units.

4. The profile follows capture direction. Reversing the path moves a sample at distance d to L − d for total length L, with its elevation unchanged.

5. Choose **Export 3D Features** for map XYZ, **Export 2D Profile** for distance and height geometry, or **Export Distance/Elevation Table** for numeric samples.
