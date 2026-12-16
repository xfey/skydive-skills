---
name: libreoffice-draw-dimensions
title: "Dimension lines and measurement labels"
description: "Control measured spans, extension lines, units and arrow appearance."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Dimension Lines", "Units", "Precision"]
sources:
  - title: "Dimensioning"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/05150000.html"
  - title: "Line"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05200000.html"
  - title: "About Layers"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/layers.html"
---

# Dimension lines and measurement labels

Choose a dimension line from the Drawing toolbar’s lines and arrows tools. Drag between measurement endpoints.

1. The line belongs to **Dimension Lines**. Make this layer visible and unlocked if the measurement cannot be selected.

2. Right-click the line and choose **Dimensions**. Set the line distance and extension overhang to clear nearby geometry.

![Endpoints · Offset · Label](./assets/draw-dimensions.svg)

3. Specify the measurement unit, decimal places and label position. Keep the generated value to reflect changes in length.

4. Use `Format > Line` to change stroke width and arrowheads independently of the measurement format.
