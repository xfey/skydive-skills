---
name: gimp-rotate-colors
title: "旋转颜色的来源与目标弧段"
description: "将一段色相映射到另一段，单独处理近中性色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["旋转颜色", "来源弧段", "色轮", "目标弧段", "色彩调整"]
sources:
  - title: "GIMP 3.0 — Rotate Colors"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-color-rotate.html"
  - title: "GIMP 3.0 — The “Map” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-colors-map-menu.html"
---

# 旋转颜色的来源与目标弧段

两只色轮在端点间映射角度，弧段宽度决定保留多少色相差异。

`颜色 > 映射 > 旋转颜色`

1. 拖来源的两个控制柄包围目标色相。跨过 0° 红色时确认顺时针设置。
2. 分别设目标起止位置。弧长相同可平移色段并大致保留色差。
3. 缩短输出弧压缩色差，拉长则分散色相。反向可颠倒色相次序。

![来源弧段 · 色轮 · 目标弧段](./assets/diagram.svg)

4. 用灰色阈值界定近中性色，决定保留原样还是按指定色相处理。
5. 检查色相不稳定的低饱和边缘。可降低阈值或用选区限制映射。
