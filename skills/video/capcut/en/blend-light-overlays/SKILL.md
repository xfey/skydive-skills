---
name: capcut-blend-light-overlays
title: "Blend modes and overlay opacity"
description: "Compare Screen, Multiply and Overlay by neutral background color, then animate opacity across a cut."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Blend, Screen, Multiply, Overlay, light leaks, particles]
sources:
  - title: "CapCut PC: Overlay Blending Mode Tutorial · How 2 Wow"
    url: "https://www.youtube.com/watch?v=br81TTzs3nE"
  - title: "剪映的混合模式作用很大 详细教程来了 · 紅姐剪輯教學"
    url: "https://www.youtube.com/watch?v=7-ZOMvWfIY0"
  - title: "剪辑你不能不会的进阶技巧，混合模式和透明图层！一个视频给你讲明白#剪映教程 · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=KGAdXx1sgb4"
---

# Blend modes and overlay opacity

A neutral blend color leaves the underlying pixel unchanged. Use the overlay’s background tone to choose the appropriate mode.

1. Put particles or a light leak above the cut. In `Video > Basic > Blend` choose **Screen** for black footage. If black looks milky, lower shadows on the overlay until the haze clears.

2. Choose **Multiply** for dark detail on white. White leaves the base unchanged while darker values darken it. Raise the overlay highlights if a gray background dims the entire image.

![Effect plates and their neutral backgrounds](./assets/comparison.svg)

3. Use **Overlay** for texture centered on **50% gray**. Values above and below neutral gray add contrast. Start at **15% Opacity** and compare the midtones.

4. For a brief leak keyframe **Opacity** from **0%** six frames before the cut to **65%** at the cut and back to **0%** eight frames later.

![Black particle plate and Screen composite](./assets/before-after.png)
