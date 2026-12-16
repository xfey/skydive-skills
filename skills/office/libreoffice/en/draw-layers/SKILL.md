---
name: libreoffice-draw-layers
title: "Layers, visibility and printing"
description: "Separate object editing, display and print access from stacking order."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Layers", "Lock", "Printable"]
sources:
  - title: "About Layers"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/layers.html"
  - title: "Moving Objects to a Different Layer"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/layer_move.html"
  - title: "Working With Layers"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/layer_tipps.html"
---

# Layers, visibility and printing

Choose `Insert > Layer` in Draw. The bottom tabs select the active layer for new objects.

1. Name the layer and set **Visible**, **Printable** and **Locked** independently. A visible guide layer can be excluded from print.

2. To move an object, press and hold it until its edges flash, then drag it onto the destination layer tab.

![Visible · Printable · Locked](./assets/draw-layers.svg)

3. Choose `Format > Layer` to revise the current layer. Unlock it before trying to select its objects.

4. Layer tabs do not set ordinary stacking order. Use `Shape > Arrange` for overlap. The Controls layer stays in front.
