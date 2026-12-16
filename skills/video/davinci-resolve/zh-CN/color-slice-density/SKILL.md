---
name: davinci-resolve-color-slice-density
title: "色彩切片的中心、密度与减色饱和度"
description: "调整七个重叠色相区间的取样权重，分别控制密度与色相偏转。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色彩切片", "密度", "饱和度", "肤色"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3129–3134"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3129"
---

# 色彩切片的中心、密度与减色饱和度

色彩切片包含六个颜色矢量和独立的肤色区。相邻色区平滑交叠，同一像素可能受多个色区影响。

1. 按 **Shift+6** 到调色页，打开 `色彩切片`（ColorSlice）。按住单个切片的突出显示图标查看选区，明亮的中心线表示权重最高的色相。

2. 在固定扇区内拖动 `中心` 改变取样色相。`色相` 改变所选颜色的输出方向，同时保留取样中心。

3. 用 `密度` 改变高饱和颜色的亮度，用 `饱和度` 调整减色法的色彩强度。对照波形图与矢量示波器区分两种变化。

![切片控制分别影响输入权重、输出色相与亮度](./assets/diagram.svg)

4. 全局 `Den.Depth` 控制密度调整对亮部的影响。全局色相、饱和度与密度影响所有切片。

5. 单个切片的重置按钮只清除该矢量的调整。要限制画面区域，在同一校正器添加窗口。
