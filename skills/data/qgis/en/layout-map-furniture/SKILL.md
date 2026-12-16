---
name: qgis-layout-map-furniture
title: "Scale bar segments and north arrow alignment"
description: "Link distance and direction indicators to the intended map item and account for rotation."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Map rotation", "Scale Bar", "North Arrow", "Add Scale Bar", "Map"]
sources:
  - title: "QGIS 3.44 · Scale bar"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_scale_bar.html"
  - title: "QGIS 3.44 · Images and north arrows"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_image.html"
---

# Scale bar segments and north arrow alignment

Each indicator refers to a layout map. An inset and the main map can have different scales and north directions.

1. In the layout use **Add Item → Add Scale Bar**. In **Item Properties → Map** choose the map it describes. Set the distance units before entering segment sizes.

2. Under **Segments** set the number to the right of zero and subdivisions to the left. A fixed distance per segment changes printed length as map scale changes. A width range lets QGIS adjust the distance.

![Indicators linked to a map](./assets/controls.svg)

3. Use **Add Item → Add North Arrow** and open its image rotation settings. Enable **Sync with map** and select the same map. Changing **Map rotation** then turns the arrow too.

4. Choose **Grid north** for the projected grid or **True north** for the direction to the geographic pole at map center. An extra rotation offset corrects artwork that points sideways.
