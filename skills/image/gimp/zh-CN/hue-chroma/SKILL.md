---
name: gimp-hue-chroma
title: "色相-浓度与分色饱和度"
description: "选择全局 LCh 调整或只编辑一个色相范围。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["色相-浓度", "色相-饱和度", "LCh", "重叠", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Hue Chroma"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-hue-chroma.html"
  - title: "GIMP 3.0 — Hue-Saturation"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-hue-saturation.html"
---

# 色相-浓度与分色饱和度

LCh 将色相角、浓度和亮度分开。色相-饱和度还提供独立颜色分区。

`颜色 > 色相-浓度`

1. 调色相让颜色绕中性轴旋转。只改鲜艳程度时色相留零。
2. 降低浓度使颜色趋近中性灰。增加时逐步调整，观察高饱和边缘是否超出色域。
3. 用亮度调明暗。比较原先等亮的色块，检查是否有意外偏移。

![色相角 · 浓度 · 亮度](./assets/diagram.svg)

4. 只改一个色区时打开`颜色 > 色相-饱和度`，选颜色按钮而非中央总控。
5. 增加重叠让相邻色区过渡柔和。同色还需在其他位置保留时配合空间选区。
