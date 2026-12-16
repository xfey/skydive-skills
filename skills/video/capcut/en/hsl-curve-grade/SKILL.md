---
name: capcut-hsl-curve-grade
title: "HSL color ranges and luma curves"
description: "Adjust hue, saturation and brightness by color range, then shape contrast with a three-point luma curve."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [color grading, HSL, curves, luma, contrast]
sources:
  - title: "Master Color Grading in CapCut: Achieve Cinematic Quality Easily"
    url: "https://www.capcut.com/resource/capcut-color-grading"
  - title: "Master Capcut Color Grading in 30 Minutes · Content Creators"
    url: "https://www.youtube.com/watch?v=6ZQLtduEbZ4"
  - title: "1分钟学会HSL调色案例 · 电脑版剪映剪辑入门技巧 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV17DK26jExW/"
---

# HSL color ranges and luma curves

HSL affects all pixels in the selected hue range. The luma curve remaps brightness across the image. Balance the source before combining them.

1. In `Adjust > Basic` (**Adjustment** in older versions), set **Temp** and **Tint** using a neutral area. Use **Highlights** to recover bright detail where available.
2. In `Adjust > HSL` choose a swatch. **Hue** shifts the color, **Saturation** changes its strength and **Brightness** changes its lightness. Compare blue at **−20 / −10 / −8** with orange at **0 / −5 / +5** in that order.

![Separate blue and orange HSL settings](./assets/hsl.svg)

3. Open `Adjust > Curves` and use the white **Luma** curve. Put a point at the center to hold midtones. Pull the quarter point slightly down and push the three-quarter point up, leaving both ends fixed.
4. Read the grid as input → output percentages. Try **25 → 21**, **50 → 50**, **75 → 79**. Moving either outer control closer to the diagonal reduces contrast in that range.

![Master curve with a fixed midpoint and gentle S bend](./assets/curve.svg)

![Example of a blue-range hue shift with a separate warm range](./assets/before-after.png)
