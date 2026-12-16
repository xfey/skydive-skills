---
name: qgis-layout-map
title: "Print layout map extents, locked layers and styles"
description: "Set a map item’s extent and control which parts of the project layer state it follows."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Map extent", "Lock layers", "Lock styles for layers", "New Print Layout", "Add Map"]
sources:
  - title: "QGIS 3.44 · Print layouts"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html"
  - title: "QGIS 3.44 · Layout map item"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_map.html"
---

# Print layout map extents, locked layers and styles

The page frame, visible map extent and layer list are independent settings on a layout map.

1. Press **⌘P** (**Ctrl+P**) for **Project → New Print Layout**. Name the layout and draw a rectangle with **Add Item → Add Map**. Select it to expose **Item Properties**.

2. Drag the item itself to position the frame. Use **Move item content** to pan inside it. Set **Scale** numerically or use **Set to Map Canvas Extent** to take the main view’s bounds.

![What follows the project](./assets/controls.svg)

3. Choose **Lock layers** to capture the current layer set. Also enable **Lock styles for layers** to preserve their current appearance. A layer lock alone still allows later style changes to show.

4. For a map that should track a named configuration choose **Follow map theme**. To capture a theme once use the layer list menu instead. Set each inset’s layer policy separately.
