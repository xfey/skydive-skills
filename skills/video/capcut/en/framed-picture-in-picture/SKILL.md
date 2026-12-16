---
name: capcut-framed-picture-in-picture
title: "Picture-in-picture borders and drop shadows"
description: "Use rectangular masks and opacity to build an inset with independently adjustable border width and shadow offset."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [picture in picture, border, drop shadow, Rectangle, compound clip]
sources:
  - title: "CapCut PC Drop Shadow Tutorial (Works on Videos, Images, Stickers & Cutouts!) · Ted's Tricks"
    url: "https://www.youtube.com/watch?v=L0jFI-hwuq8"
  - title: "3天学会视频剪辑（二）关键帧/蒙版/画中画/跟踪/抠像功能 全方位实操讲解#剪辑教程 · 大头圆圆 "
    url: "https://www.youtube.com/watch?v=E7uhnixtftA"
  - title: "How to Create a Shadow Frame Effect on CapCut PC (2024) | Step-By-Step Guide · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=tYp-ehE_skQ"
---

# Picture-in-picture borders and drop shadows

A backing layer defines the border. A second, offset layer creates the shadow. Combining all three layers keeps their relative positions fixed.

1. Place the inset above the background. Use `Video > Basic > Transform` to adjust **Scale** and **Position**. Start with an inset about one quarter of the canvas width.

2. Insert white solid media between them. Use `Video > Mask > Rectangle` with zero feather. Drag the four edges to show an even **4 px** rim on a 1080p canvas.

![Stack order of the shadow, border and inset](./assets/comparison.svg)

3. Below the white plate, mask a black solid to the same outside size. Offset its mask down and right by about **8 px**, feather slightly and set `Blend > Opacity` to **35%**.

4. Align the durations of the inset, border and shadow. Select only those layers and right-click **Create compound clip**. Keyframe the compound’s **Position** to move them as a unit.

![Inset before and after adding a border and shadow](./assets/before-after.png)
