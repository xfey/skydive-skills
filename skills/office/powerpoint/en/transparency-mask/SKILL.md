---
name: powerpoint-transparency-mask
title: "Picture transparency and gradient masks"
description: "Fade an entire bitmap, expose one color or simulate a directional fade against a solid background."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Transparency, Gradient Fill, gradient stops, Picture or texture fill]
sources:
  - title: "Make a picture transparent | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/make-a-picture-transparent"
  - title: "Gradient Stops in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/fillslinesandeffects/2016/gradient-stops.html"
  - title: "PPT中渐变的运用教程 - 优品PPT"
    url: "https://www.ypppt.com/article/2017/4090.html"
---

# Picture transparency and gradient masks

Use `Picture Format > Transparency > Picture Transparency Options`. At 0% the image is opaque. At 100% only lower layers show. The setting affects the whole picture.

1. For a single flat color, use `Picture Format > Color > Set Transparent Color` and click a pixel. Similar shades and antialiased edges can remain visible.

2. For a shaped mask, draw a closed shape and open `Format Shape > Fill > Picture or texture fill > Insert`. Adjust **Transparency** there. Edit the outline using **Edit Points**.

![Opaque (0%) · Transparency (50%) · Linear overlay (100% → 0%)](./assets/transparency-mask.svg)

3. For a fade, place a rectangle without an outline above the picture. Choose **Gradient fill > Linear**. Keep two stops at 0% and 100% position, both matching the slide background.

4. Set stop transparency to 100% on the visible side and 0% on the hidden side. Reverse **Direction** to flip the fade. This overlay covers underlying detail and exports as part of the composition.
