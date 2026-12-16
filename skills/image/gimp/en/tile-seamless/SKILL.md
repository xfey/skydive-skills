---
name: gimp-tile-seamless
title: "Seamless tiles and wrapped offsets"
description: "Expose edge seams, repair both axes and register a reusable pattern."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Tile Seamless", "Repeat", "Center seam", "Paired edges", "Filters"]
sources:
  - title: "GIMP 3.0 — Tile Seamless"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-tile-seamless.html"
  - title: "GIMP 3.0 — Offset"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-offset.html"
  - title: "GIMP 3.0 — Patterns"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-patterns.html"
---

# Seamless tiles and wrapped offsets

A half-width and half-height wrap moves the four original corners to the middle.

`Filters > Map > Tile Seamless`

1. Work on a single tile. Compare the automatic blend with the original because it can repeat details inside the tile.
2. For manual repair use `Layer > Transform > Offset`, select the half-size offset and wrap the displaced pixels around.
3. Clone across the center seams with **C**. Keep the outer edges unchanged so the new opposite sides remain paired.

![Repeat · Center seam · Paired edges](./assets/diagram.svg)

4. Repeat the offset or preview several copies side by side. Check both the junction and conspicuous repeated marks.
5. Copy the finished tile and use `Edit > Paste as > Paste as New Pattern`. Choose the new resource in Bucket Fill with pattern fill enabled.
