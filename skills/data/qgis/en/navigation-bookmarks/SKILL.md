---
name: qgis-navigation-bookmarks
title: "Map navigation, selection extents and spatial bookmarks"
description: "Recover a previous map extent and store reusable views in a project or user profile."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Canvas", "Selection", "Spatial bookmark", "Space", "Zoom to Selection"]
sources:
  - title: "QGIS 3.44 · Map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/map_view.html#bookmarking-extents-on-the-map"
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html"
---

# Map navigation, selection extents and spatial bookmarks

The extent describes a rectangle in map coordinates. The scale also depends on the canvas dimensions.

1. Hold **Space** and drag to pan during another tool. Roll the wheel over the point of interest. Enter a denominator in the status bar scale box for a reproducible scale.

2. **View → Zoom to Selection** with **⌘J** (**Ctrl+J**) frames selected features. **Zoom Last** steps back through extent history without undoing feature edits.

![Extent history and storage](./assets/controls.svg)

3. Choose **View → New Spatial Bookmark** with **⌘B** (**Ctrl+B**). Name the extent and choose project storage to travel with the project or user storage for reuse across projects.

4. Expand **Spatial Bookmarks** in **Browser** and double-click an entry. A bookmark restores an extent. Layer visibility comes from the current map theme.
