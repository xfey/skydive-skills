---
name: affinity-photo-procedural-texture-equations
title: "过程化纹理的通道与方程式坐标"
description: "编写实时通道表达式，或用参数化畸变重新映射像素坐标。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["自定义输入", "笛卡儿", "过程化纹理", "方程式", "环绕"]
sources:
  - title: "Affinity Photo 2 · 过程化纹理"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_proceduraltexture.html"
  - title: "Affinity Photo 2 · 方程式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_equations.html"
  - title: "Affinity Photo 2 · 畸变滤镜"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/distortionFilters.html"
---

# 过程化纹理的通道与方程式坐标

编写实时通道表达式，或用参数化畸变重新映射像素坐标。

1. 在图层面板的 **实时滤镜 > 过程化纹理** 中添加一行 **方程**。仅指定 R，输入 `1-R` 反转归一化红色值，保留绿、蓝和 Alpha。

2. 在 **自定义输入** 添加名为 `a` 的 0–1 滑块。改用 `R*(1-a)` 可调节衰减量。用相对坐标 `rx` 与 `ry` 建立纹理时可在画布上拖动原点。

![过程化纹理的通道与方程式坐标 · 过程化纹理 · 方程式 · 环绕](./assets/controls.svg)

3. 要变换像素，在像素副本上使用 **滤镜 > 畸变 > 方程式**。选 **笛卡儿**，在 x 栏输入 `x+20*a`，y 栏输入 `y`。**参数 A** 控制水平取样偏移。

4. **极** 坐标使用半径和角度。越界时选 **环绕** 平铺、**镜像** 反射或 **重复** 延伸边缘像素。应用方程式会写入变换结果。
