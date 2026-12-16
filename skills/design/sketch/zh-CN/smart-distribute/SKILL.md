---
name: sketch-smart-distribute
title: "Tidy 整理与智能分布手柄"
description: "整理间距不一的选区，拖动间隙并在保留行列结构的情况下交换位置。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["智能分布", "整理", "网格", "换位"]
sources:
  - title: "Aligning layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/aligning-layers/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Tidy 整理与智能分布手柄

多选散放的图层，悬停在 **Inspector → Design → Tidy** 预览行列。点击后按选区范围均匀排列。

- 大致成行或成列时，可直接在 **Tidy** 旁输入水平或垂直间距，单独整理一个方向。

- 选中至少两个等距排列的图层。拖动层间的 **Smart Distribute** 手柄调间距，网格中可分别改行距和列距。

![间隙手柄调整距离，圆形手柄用于交换图层位置](./assets/smart-distribute.svg)

- 拖动图层中心的圆形手柄调整行内顺序。选中整个网格后，拖到另一层上方即可交换位置，行数保持不变。

- 手柄缺失通常是间距不等或屏幕上选区过小。先应用 **Tidy**，再按 **⌘2** 放大选区。

- 需要从单层复制出更多单元时，选 **Arrange → Make Grid**。拖右下手柄调整行列数，再调间距。
