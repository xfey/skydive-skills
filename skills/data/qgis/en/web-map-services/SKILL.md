---
name: qgis-web-map-services
title: "XYZ tiles, WMS images and WFS features"
description: "Choose a web layer by request type, available geometry and server limits."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["XYZ", "WMS", "WFS", "Browser", "New Connection"]
sources:
  - title: "QGIS 3.44 · Opening data"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/opening_data.html"
  - title: "QGIS 3.44 · OGC clients"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_ogc/ogc_client_support.html#wms-wmts-client"
---

# XYZ tiles, WMS images and WFS features

A rendered tile, a map image and a feature response support different operations in the canvas.

1. In **Browser** right-click **XYZ Tiles → New Connection**. Enter a URL template containing `{z}/{x}/{y}` in the order required by the provider. Match the supported zoom range.

2. Use **⌘L** (**Ctrl+L**) and **WMS/WMTS**. Create a connection with the capabilities endpoint, click **Connect** and choose a layer, image format and advertised CRS. PNG can preserve transparency.

![Server responses](./assets/controls.svg)

3. WMS renders a requested extent. WMTS offers fixed tile matrices. A WMS identify response depends on server support for `GetFeatureInfo`.

4. For geometry use **Layer → Add Layer → Add WFS / OGC API - Features Layer**. Connect and select a feature type. Extent filters and server page limits affect how many records arrive.
