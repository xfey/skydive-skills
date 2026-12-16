---
name: qgis-data-defined-overrides
title: "Data defined overrides for size, color and rotation"
description: "Map a property to a field or expression and scale symbol sizes over a bounded range."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Data defined override", "Assistant", "Size", "scale_linear", "Rotation"]
sources:
  - title: "QGIS 3.44 · Symbol selector"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/symbol_selector.html#configuring-a-symbol"
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#data-defined-override-setup"
---

# Data defined overrides for size, color and rotation

The override button beside a property evaluates its binding for each feature. The base setting remains available.

1. In **F7 → Symbology** click a marker symbol and open **Data defined override** beside **Size**. Pick a numeric field directly if its values already match the symbol units.

2. Use **Assistant** to set input limits and output sizes. In millimeters the marker keeps its printed size. Map units make its screen size follow zoom.

![Linear marker diameter in millimeters](./assets/controls.svg)

3. For a 2–8 mm diameter choose **Edit** and use `scale_linear(coalesce("value",0),0,100,2,8)`. The endpoints clamp values outside the range and NULL maps to 2.

4. Bind an angle field separately to rotation or return a color with `color_rgb(40,150,95)`. Deactivate a binding to see the base property again while retaining the expression.
