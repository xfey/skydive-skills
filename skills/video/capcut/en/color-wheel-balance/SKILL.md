---
name: capcut-color-wheel-balance
title: "RGB parade and primary color wheels"
description: "Diagnose a cast by tonal range and adjust Shadows, Midtones or Highlights while monitoring neutral areas."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Color wheels, RGB parade, scopes, shadows, white balance]
sources:
  - title: "How to Use the Color Wheel in CapCut PC Pro · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=KOhyDJU8qsw"
  - title: "【剪映百问百答】调色示波器 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=rAsTRngTQRU"
  - title: "剪映色轮调色入门｜一级色轮和LOG色轮有什么区别？亮部、暗部、中灰、偏移一次讲清#剪映教程 · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=3BI1huMF_G4"
---

# RGB parade and primary color wheels

The RGB parade separates channels horizontally. At the same image position, a neutral area should have similar heights in all three traces. Colored areas normally differ.

1. Enable **Color scopes** in the player menu. In **RGB parade** locate the same neutral patch within each channel by its horizontal position. Avoid clipped black or white.

2. Compare the patch heights. If green sits above red and blue only in the dark band, open `Adjust > Color wheels` and select the primary wheels.

![Shadow parade, wheel direction and corrected neutral patch](./assets/comparison.svg)

3. Drag **Shadows** a small distance toward magenta until the three traces approach the same height. Leave colored objects out of the comparison.

4. Check adjacent tonal ranges after each move. Reduce the correction if **Midtones** or **Highlights** shift unintentionally. Use **Offset** for a cast shared across all ranges.
