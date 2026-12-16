---
name: libreoffice-draw-vectorize
title: "Bitmap color reduction and vectorization"
description: "Control polygon detail and remove unwanted color regions."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Color Replacer", "To Polygon", "Vectorization"]
sources:
  - title: "Converting Bitmap Images into Vector Graphics"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/vectorize.html"
  - title: "To Polygon"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/13050200.html"
  - title: "Replacing Colors"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/eyedropper.html"
---

# Bitmap color reduction and vectorization

Select a bitmap in Draw. For preliminary cleanup open `Tools > Color Replacer` and sample a source color.

1. Set tolerance and a replacement color or transparency. Higher tolerance includes more neighboring shades.

2. Choose `Shape > Convert > To Polygon`. The color count limits the palette used to create filled vector regions.

![Bitmap · Reduction · Vector](./assets/draw-vectorize.svg)

3. Increase point reduction to discard small regions measured in pixels. Use hole filling if discarded details leave unwanted gaps.

4. Update the preview before conversion. More colors retain tonal variation but generate more polygons to edit.
