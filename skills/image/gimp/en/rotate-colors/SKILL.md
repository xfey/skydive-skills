---
name: gimp-rotate-colors
title: "Rotate Colors source and destination arcs"
description: "Map one hue interval into another and control near-neutral colors."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Rotate Colors", "Source arc", "Hue wheel", "Output arc", "Color"]
sources:
  - title: "GIMP 3.0 — Rotate Colors"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-color-rotate.html"
  - title: "GIMP 3.0 — The “Map” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-colors-map-menu.html"
---

# Rotate Colors source and destination arcs

The two wheels map angles between endpoints. Their arc widths determine how much hue separation survives.

`Colors > Map > Rotate Colors`

1. Drag both source handles around the intended hues. Check the clockwise setting when the interval crosses red at 0°.
2. Set the destination start and end independently. Equal arc lengths shift the interval with similar separation.
3. Narrow the output arc to compress color differences or widen it to spread them apart. Reverse direction to reverse hue ordering.

![Source arc · Hue wheel · Output arc](./assets/diagram.svg)

4. Use the gray threshold to define near-neutrals. Decide whether to leave them alone or treat them as a chosen hue.
5. Check weakly saturated boundaries where hue is unstable. Reduce the threshold or confine the mapping with a selection.
