---
name: gimp-threshold-posterize
title: "阈值区间与色相分离级别"
description: "选择二值蒙版，或分别减少每个通道的色阶数量。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["阈值", "色相分离", "二值蒙版", "量化", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Threshold"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-threshold.html"
  - title: "GIMP 3.0 — Posterize"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-posterize.html"
---

# 阈值区间与色相分离级别

阈值按范围分类像素，色相分离则逐通道量化。

`颜色 > 阈值`

1. 选区分度高的通道，在直方图上拖出白色区间的上下限。
2. 8 位标尺下 **128–255** 保留亮部为白色。改为 **80–160** 则只取中段，两端都变黑。
3. 自动阈值可作起点。二值化会丢弃半选值，需柔边时改用色阶。

![区间 · 二值蒙版 · 分级量化](./assets/diagram.svg)

4. 需要阶梯色调时对原图使用`颜色 > 色相分离`。RGB 各两级最多可有八种颜色组合。
5. 逐渐提高级别，直到保留所需过渡。要精确控制导出色板，在副本上转索引模式。
