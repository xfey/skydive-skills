---
name: gimp-curves
title: "曲线锚点、斜率与通道取样"
description: "从图像色调放置控制点，用固定锚点限制调整范围。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["曲线", "S 曲线", "RGB", "控制点", "反差"]
sources:
  - title: "GIMP 3.0 — Curves"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-curves.html"
  - title: "GIMP 3.0 — Levels"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-levels.html"
---

# 曲线锚点、斜率与通道取样

横轴是输入，纵轴是输出。曲线越陡，该段局部反差越大。

`颜色 > 曲线`

1. 选明度或单个颜色通道。点击图像在图表中定位对应色调。
2. 按 **Shift** 点图像给当前通道加点。按 **Cmd**（Windows/Linux 为 **Ctrl**）点图像给各通道加点。
3. 8 位读数中固定 **128 → 128**。试设 **64 → 54** 和 **192 → 202** 形成 S 曲线。

![原始映射 · S 曲线 · 蓝通道](./assets/diagram.svg)

4. 在蓝通道下拉控制点会相对增加黄色。无需修改的色调在对角线附近加点固定。
5. 查看端点有无平段与剪切。只重置当前通道可保留其他通道的曲线。
