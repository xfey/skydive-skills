---
name: libreoffice-draw-align-distribute
title: "Alignment and equal spacing"
description: "Distinguish common edges, evenly spaced centers and uniform gaps."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Align Objects", "Distribute Selection", "Spacing"]
sources:
  - title: "Arranging, Aligning and Distributing Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/align_arrange.html"
  - title: "Align Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05070000.html"
  - title: "Distribute"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05360000.html"
---

# Alignment and equal spacing

Select objects together and open `Shape > Align Objects` in Draw.

1. Align to a left, right, top or bottom edge or a common centerline. Multiple objects use the selection bounds.

2. With at least three objects choose `Shape > Distribute Selection`. The outermost objects define the available span.

![Align · Centers · Spacing](./assets/draw-align-distribute.svg)

3. Center distribution makes the distances between centers equal. Unequal widths can still leave unequal visible gaps.

4. Choose spacing distribution to equalize edge-to-edge gaps. Leave the other axis unchanged to preserve its alignment.
