---
name: capture-one-curve-channels
title: "RGB、亮度与单通道曲线"
description: "曲线上的点把横轴输入色调映射到纵轴输出值。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["曲线", "亮度", "红色通道", "Curve", "Luma", "RGB", "Red Channel"]
sources:
  - title: "The Curve tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002612118-The-Curve-tool-overview"
  - title: "Improving contrast without altering saturation in the Curve tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002604017-Improving-contrast-without-altering-saturation-in-the-Curve-tool"
  - title: "Correcting color casts in the Curve tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002612498-Correcting-color-casts-in-the-Curve-tool"
  - title: "The Curve tool"
    url: "https://support.captureone.com/hc/zh-cn/articles/360002612118-The-Curve-tool"
---

# RGB、亮度与单通道曲线

**曲线**上的点把横轴输入色调映射到纵轴输出值。

1. 打开**调整 > 曲线**。点对角线加点，或用曲线吸管在查看器定位。点移至对角线上方会提高数值，下方则降低。

2. 在 **RGB** 上压低约四分之一处的点，抬高约四分之三处的点。中段斜率增加会提升反差，饱和度也可能增加。

![RGB · S 曲线 (饱和度可能升高) · 亮度 · S 曲线 (保持饱和度) · 红色通道 (上移加红 · 下移偏青)](./assets/controls.svg)

3. 要保持饱和度，撤销上述 RGB 调整，改在**亮度**页画 S 形。固定中点可锁定该灰阶。两条曲线同时保留会叠加反差。

4. 在 **R / G / B** 页，上提分别加红、绿、蓝，下压分别偏青、洋红、黄。用相邻锚点限制作用范围。
