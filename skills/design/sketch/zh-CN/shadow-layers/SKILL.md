---
name: sketch-shadow-layers
title: "投影、内阴影与扩展量"
description: "分别调整偏移、模糊与扩展量，在内外边缘间转换多重阴影。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["投影", "内阴影", "模糊", "扩展"]
sources:
  - title: "Shadows"
    url: "https://www.sketch.com/docs/components-and-styles/styling/shadows/"
  - title: "Managing style properties"
    url: "https://www.sketch.com/docs/components-and-styles/styling/managing-style-properties/"
---

# 投影、内阴影与扩展量

在 **Inspector → Style** 点 **Shadows** 或 **Inner Shadows** 旁的 **+**。每行分别控制颜色、混合模式和几何参数。

- **X** 和 **Y** 控制阴影位移。X 为 0、Y 为正得到水平居中的下方投影。Y 取负可反转垂直偏移。

- **Blur** 柔化边缘，**Spread** 向四周扩张或收缩。模糊为零时，扩展 4 会让投影总宽增加 8 像素。

![同一偏移的外投影、内阴影和增加扩展量的投影](./assets/shadow-layers.svg)

- 再加一行，将贴近边缘的小投影与宽而柔的投影分开。依次关闭各行可查看各自效果。

- 右键点该行选 **Change to Inner Shadow** 或 **Change to Drop Shadow**。内阴影沿形状内缘显示。

- 组上的阴影跟随内部图层轮廓。若要连续的矩形投影，将阴影加到矩形背景层。
