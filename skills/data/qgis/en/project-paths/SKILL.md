---
name: qgis-project-paths
title: "Browser favorites and relative project paths"
description: "Control how a saved project finds file layers when folders move or a project is saved elsewhere."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Favorites", "Relative", "Absolute", "Browser", "Add to Favorites"]
sources:
  - title: "QGIS 3.44 · QGIS configuration"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/qgis_configuration.html#general-properties"
  - title: "QGIS 3.44 · Browser panel"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/browser.html#favorites"
---

# Browser favorites and relative project paths

A Browser favorite shortens navigation. The project records its own source paths.

1. In **View → Panels → Browser**, right-click a directory and choose **Add to Favorites**. Expand the saved shortcut to load files from that location.

2. Open **Project → Properties → General → Save paths**. With **Relative**, a local file below the project directory can be recorded as `./data/map.gpkg`.

![References from a project file](./assets/controls.svg)

3. Move the project and data together to preserve that relationship. **Absolute** keeps the full location and suits a fixed mount shared under the same path.

4. **Project → Save As** with **⌘⇧S** (**Ctrl+Shift+S**) changes the project file location. QGIS recalculates relative paths on save. External datasets stay where they were.
