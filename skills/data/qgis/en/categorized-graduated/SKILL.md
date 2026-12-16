---
name: qgis-categorized-graduated
title: "Categorized and graduated styles in Layer Styling"
description: "Classify discrete keys or numeric ranges and compare equal interval, quantile and Jenks breaks."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Categorized", "Graduated", "Equal Interval", "Quantile", "Jenks"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#categorized-renderer"
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#layer-styling-panel"
---

# Categorized and graduated styles in Layer Styling

The renderer maps a field or expression to symbols. Its class boundaries live in the style.

1. Select a vector layer, press **F7** for **Layer Styling** and open **Symbology**. **Live update** redraws during adjustments. Turn it off to group changes before applying.

2. For discrete **Categorized** values set **Value** and a color ramp, then **Classify**. Double-click a swatch to edit its symbol or a legend label to rename it without changing the key.

![Three ways to split a distribution](./assets/controls.svg)

3. For **Graduated** choose a numeric value, **Classes** and **Mode**. **Equal Interval** divides the range into equal widths. **Equal Count (Quantile)** aims for similar row counts, with ties limiting balance.

4. **Natural Breaks (Jenks)** minimizes variation within classes. Click **Classify** after changing mode. For comparable maps edit the bounds to keep identical break values across layers.
