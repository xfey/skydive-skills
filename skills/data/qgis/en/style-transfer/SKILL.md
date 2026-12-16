---
name: qgis-style-transfer
title: "Named layer styles, QML files and style transfer"
description: "Copy specific style categories and store reusable layer configurations outside the project."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Layer styles", "QML", "Copy Style", "Style Manager"]
sources:
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#managing-custom-styles"
  - title: "QGIS 3.44 · Style Manager"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/style_manager.html"
---

# Named layer styles, QML files and style transfer

A layer style can include labels, fields and forms alongside symbols. A named style belongs to one layer until transferred.

1. Right-click the source in **Layers → Styles → Copy Style** and choose the required categories. Use **Styles → Paste Style** on a compatible destination. Copy only symbology to retain destination forms.

2. To keep alternate configurations on one layer, open **Layer Properties → Style** and add a named style before changing the renderer. Switch names to recall each configuration.

![Three scopes for style reuse](./assets/controls.svg)

3. Use **Style → Save Style** and choose **QGIS Layer Style File** for a `.qml` file. Select categories in the save dialog. The file stores settings while geometries remain in their data source.

4. Choose **Load Style** on a compatible layer. Expressions still reference the original field names. For individual reusable symbols and color ramps use **Settings → Style Manager**.
