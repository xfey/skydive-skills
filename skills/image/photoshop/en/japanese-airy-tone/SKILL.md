---
name: photoshop-japanese-airy-tone
title: "Japanese airy pastel portraits"
description: "Lift the shadows, brighten skin tones and shift yellow-greens toward mint with Camera Raw and Curves."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Japanese airy tone, pastel, high key, Camera Raw, portrait, 日系小清新]
sources:
  - title: "Make color and tonal adjustments in Adobe Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/using/make-color-tonal-adjustments-camera.html"
  - title: "小清新，调出日系小清新色调照片 - 调色效果 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2022/149978.html"
  - title: "Adjust color and tone with Curves adjustment"
    url: "https://helpx.adobe.com/photoshop/using/curves-adjustment.html"
  - title: "Apply and manage Smart Filters in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/smart-filters/apply-and-manage-smart-filters.html"
---

# Japanese airy pastel portraits

For the airy look known as 日系小清新, lift shadows while preserving highlight texture. Use separate HSL ranges for skin and background colors.

1. Choose `Layer > Smart Objects > Convert to Smart Object`. Open `Filter > Camera Raw Filter` with **Shift+Cmd+A** (Windows **Shift+Ctrl+A**). In **Edit**, for a warm image start with **Temperature −5** and **Tint +3** on the filter’s relative scale.
2. Try **Exposure +0.35**, **Highlights −35**, **Shadows +40**, **Blacks +18**. If bright areas lose texture, pull Highlights toward −55 before adding exposure.
3. In **Color Mixer > Mixer**, choose **HSL**. In **Hue / Saturation / Luminance** order set **Oranges +4 / −6 / +16**, **Yellows +20 / −25 / +12**, **Greens +25 / −30 / +20**. Restore orange saturation toward 0 if lips look pale.

![HSL adjustments separate warm skin from pastel foliage](./assets/mixer.svg)

4. Click **OK**. Add `Layer > New Adjustment Layer > Curves`. In RGB set **Input → Output** to **0→12, 100→114, 210→214**, leaving white at 255. In **Blue**, set **0→7, 128→128, 255→251** for cooler shadows and creamy whites.

![RGB lift and blue channel anchored at the midpoint](./assets/curve.svg)

![Illustrated portrait with lighter hair, luminous skin and mint foliage](./assets/before-after.png)
