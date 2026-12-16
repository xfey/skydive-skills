---
name: gimp-selection-edges
title: "扩大、收缩、边界与羽化"
description: "分别调整选区边缘位置和过渡柔和度。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["扩大", "收缩", "边界", "羽化", "删除孔洞"]
sources:
  - title: "GIMP 3.0 — Grow"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-selection-grow.html"
  - title: "GIMP 3.0 — Feather"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-selection-feather.html"
  - title: "GIMP 3.0 — Border"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-selection-border.html"
---

# 扩大、收缩、边界与羽化

尺寸操作移动边界，羽化将选区权重分散到边界两侧。

`选择 > 扩大`

1. 输入向外扩大的像素距离。用`选择 > 收缩`内收边缘，排除杂边。
2. 扩大可能封住窄缝。`选择 > 删除孔洞`可填掉各种宽度的封闭孔洞。
3. 用`选择 > 边界`沿轮廓保留一圈，设宽度并选硬边、平滑或羽化样式。

![扩大 · 边界 · 羽化](./assets/diagram.svg)

4. 用`选择 > 羽化`让整条边界逐渐过渡。按 **Shift+Q** 查看。
5. 用`选择 > 锐化`将半选值按阈值分成两级。要保留原有柔边，先存为通道。
