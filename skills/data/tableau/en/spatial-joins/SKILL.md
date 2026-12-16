---
name: tableau-spatial-joins
title: "Spatial joins with Intersects"
description: "Match coordinates to polygons in the physical layer and account for unmatched or multiply matched points."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Intersects", "Spatial join", "MAKEPOINT"]
sources:
  - title: "Tableau · Join Spatial Files in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_spatial_join.htm"
  - title: "Tableau · Join Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/joining_tables.htm"
  - title: "Tableau · Spatial Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_spatial.htm"
---

# Spatial joins with Intersects

A spatial join produces one row per matching pair of geometries. Overlapping areas can repeat a point.

1. Connect to a spatial file. On **Data Source** double-click the logical table to open the physical canvas. Use **Connections → Add** for another source and drag its table inside.

2. Click the join icon. Choose a polygon geometry on one side. For numeric coordinates on the other choose **Create Join Calculation** and enter `MAKEPOINT([Lat],[Lon])`.

![Points · Intersects · Matches](./assets/controls.svg)

3. Open the `=` operator and choose **Intersects**. Both sides must return spatial fields. Use **Inner** for matches only or **Left** with points on the left to retain unmatched points.

4. Place the point key on **Rows** and count distinct area keys to reveal multiple matches. Use a distinct point count when summarizing across overlapping areas.
