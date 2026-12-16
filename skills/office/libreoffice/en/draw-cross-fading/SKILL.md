---
name: libreoffice-draw-cross-fading
title: "Cross-fading and incremental duplicates"
description: "Interpolate two shapes or repeat one with incremental transformations."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Cross-fading", "Duplicate", "Increments"]
sources:
  - title: "Cross-Fading Two Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/cross_fading.html"
  - title: "Duplicating Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/duplicate_object.html"
---

# Cross-fading and incremental duplicates

In Draw select two drawing objects and choose `Shape > Cross-fading` to generate intermediate geometry.

1. Set the number of increments. A value of `n` inserts `n` intermediates between the two originals, giving `n+2` objects.

2. Enable attribute interpolation to blend properties such as fill and line colors. The result is a static group, with no playback timing.

![Start · Increments · End](./assets/draw-cross-fading.svg)

3. Enter or ungroup the result to edit individual steps. More increments make neighboring shapes closer in appearance.

4. For a single starting shape use `Edit > Duplicate` (`Shift+F3`). Set copy count, offsets, rotation, size changes and optional end color.
