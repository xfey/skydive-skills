---
name: gimp-unsharp-mask
title: "锐化（虚光蒙版）的半径、数量与阈值"
description: "设定要锐化的边缘宽度、反差和最小差异。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["锐化(虚光蒙版)", "边缘", "反差边带", "阈值", "滤镜"]
sources:
  - title: "GIMP 3.0 — Sharpen (Unsharp Mask)"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-unsharp-mask.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-common.html"
---

# 锐化（虚光蒙版）的半径、数量与阈值

虚光蒙版把原图与模糊副本的差值按比例加回，半径决定差值对应的尺度。

`滤镜 > 增强 > 锐化(虚光蒙版)`

1. 先缩放到交付尺寸，再按 **100%** 查看最终像素。
2. 细节可从 **0.5–1.5 px** 半径试起。较大数值会突出更宽的过渡。
3. 从 **0.5** 等适中数量逐渐增加。出现亮边或暗边说明数量或半径过大。

![边缘 · 反差边带 · 阈值](./assets/diagram.svg)

4. 提高阈值直到平坦区不再起颗粒。过高会略过低反差细节。
5. 降噪后切换效果眼睛图标比较。关闭合并滤镜，以便为其他输出尺寸重调锐化。
