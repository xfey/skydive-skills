---
name: inkscape-rotate-copies
title: "Rotate copies around an origin"
description: "Create an adjustable radial repeat with optional mirrored sectors."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Rotate copies", "Origin", "Distribute evenly", "Kaleidoscope"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-copy_rotate.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-copy_rotate.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Rotate copies around an origin

Create an adjustable radial repeat with optional mirrored sectors.

1. Add **Rotate copies** in **Path → Path Effects**. Use **N** to position the origin and starting point. Their separation controls the radial placement.

2. Enter the number of copies. **Distribute evenly** sets the angular step to **360° / count** and overrides the manual rotation angle.

![Rotate copies around an origin · Origin · Partial arc · Even distribution](./assets/controls.svg)

3. Disable even distribution to leave an open arc. Change the starting angle to rotate the entire sequence without altering the interval.

4. Mirror alternate copies or choose **Kaleidoscope** for sector construction. Use split elements and unlink styles for individual colors.
