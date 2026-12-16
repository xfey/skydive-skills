---
name: photoshop-teal-orange-grading
title: "Teal and orange cinema grade in Camera Raw"
description: "Separate cool shadows from warm skin with three color wheels, then balance the grade around the face."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [color grading, teal and orange, Camera Raw, split toning, portrait]
sources:
  - title: "New and enhanced features | October 2020 release of Adobe Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/using/whats-new/2021.html"
  - title: "Split Toning Effect in Photoshop Tutorial - Shutter...Evolve"
    url: "https://www.shutterevolve.com/split-toning-effect-in-photoshop/"
  - title: "电影色调，调电影常见的青黄色调教程 - 人物调色 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2016/143003.html"
  - title: "Access Discover panel in Photoshop"
    url: "https://helpx.adobe.com/photoshop/using/photoshop-discover.html"
---

# Teal and orange cinema grade in Camera Raw

Start with a scene that has both warm highlights and a darker background. The wheels tint tonal ranges across the whole frame.

1. Choose `Layer > Smart Objects > Convert to Smart Object`, then `Filter > Camera Raw Filter` with **Shift+Cmd+A** (Windows **Shift+Ctrl+A**). Alternatively, use **Cmd+F** (Windows **Ctrl+F**) and search Discover for `Camera Raw Filter`.
2. Under **Edit > Color Grading**, select each wheel individually to enter **Hue / Saturation**. Try **Shadows 195° / 24**, **Midtones 32° / 6**, **Highlights 38° / 18**. Leave **Luminance** at 0. Radial distance controls saturation.

![Three wheel positions for cool shadows and warm midtones and highlights](./assets/wheels.svg)

3. Start with **Blending 50** and **Balance +10**. Increase Blending toward 70 for a smoother transition. If teal reaches the jaw, move Balance toward +25 to extend warmth into the midtones.
4. For a cyan cast confined to one cheek, click **OK**, select the white **Smart Filters** mask and paint black there with **Brush (B)** at 15–25% **Opacity**. This attenuates every filter on that mask.

![Blending sets overlap and positive Balance favors highlights](./assets/balance.svg)

![Illustrated dusk scene before and after the teal and orange split](./assets/before-after.png)
