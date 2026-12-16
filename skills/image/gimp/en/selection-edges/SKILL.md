---
name: gimp-selection-edges
title: "Grow, shrink, border and feather"
description: "Move a selection edge independently of transition softness."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Grow", "Shrink", "Border", "Feather", "Remove Holes"]
sources:
  - title: "GIMP 3.0 — Grow"
    url: "https://docs.gimp.org/3.0/en/gimp-selection-grow.html"
  - title: "GIMP 3.0 — Feather"
    url: "https://docs.gimp.org/3.0/en/gimp-selection-feather.html"
  - title: "GIMP 3.0 — Border"
    url: "https://docs.gimp.org/3.0/en/gimp-selection-border.html"
---

# Grow, shrink, border and feather

A size change moves the boundary. Feathering spreads the selection weight on both sides of it.

`Select > Grow`

1. Enter a pixel distance to expand outward. Use `Select > Shrink` to pull the edge inward and exclude a fringe.
2. Thin gaps may close when grown. `Select > Remove Holes` fills enclosed gaps regardless of their width.
3. Choose `Select > Border` to retain a band around the outline. Set width and choose a hard, smooth or feathered style.

![Expand · Border · Feather](./assets/diagram.svg)

4. Use `Select > Feather` for a gradual transition across the entire existing boundary. Inspect it in **Shift+Q**.
5. Use `Select > Sharpen` to threshold partial values. Save a channel first if the original softness must remain recoverable.
