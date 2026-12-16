---
name: libreoffice-draw-align-distribute
title: "对象对齐与等距分布"
description: "区分边缘对齐、中心等距和间隙相等。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "对象对齐", "均匀分布", "间距"]
sources:
  - title: "排列，对齐和分布对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/align_arrange.html"
  - title: "Align Objects"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05070000.html"
  - title: "Distribute"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05360000.html"
---

# 对象对齐与等距分布

同时选中多个对象，打开`形状 > 对象对齐`。

1. 可按左、右、上、下边缘或共同中心线对齐。多选对象以选区外框为参照。

2. 选中至少三个对象后选择`形状 > 将选中内容均匀分布`。两端对象决定分布跨度。

![对齐 · 中心 · 间距](./assets/draw-align-distribute.svg)

3. 按中心分布会使中心间距相等。对象宽度不同时，边缘空隙仍可能不同。

4. 按间距分布可统一边缘之间的空隙。另一轴保持不变即可保留原有对齐。
