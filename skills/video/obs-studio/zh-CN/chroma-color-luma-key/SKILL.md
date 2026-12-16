---
name: obs-studio-chroma-color-luma-key
title: "色度键、色值与亮度键的选择"
description: "分别按背景色度、图形颜色或明暗范围抠像，独立调整边缘。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["色度键", "色值", "亮度键"]
sources:
  - title: "Chroma Key Filter"
    url: "https://obsproject.com/zh-cn/kb/chroma-key-filter"
  - title: "Color Key Filter"
    url: "https://obsproject.com/zh-cn/kb/color-key-filter"
  - title: "Luma Key Filter"
    url: "https://obsproject.com/zh-cn/kb/luma-key-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 色度键、色值与亮度键的选择

右击源打开`滤镜`，在`效果滤镜`中添加键控滤镜。被移除的像素会露出`源`中更低的图层。

1. 有明暗变化的幕布用`色度键`。设定`关键色类型`，或选`自定义颜色`后取样`关键色`。色度比较能容忍亮度差异。

2. 逐步提高`相似度（1 - 1000）`，直到大部分背景消失。用`平滑 （1 - 1000）`柔化边缘。保留区域边缘有染色时再增加`减少关键色溢出（1 - 1000）`。

3. 纯色图形背景适合用`色值`，直接按颜色值抠像。相似度过高会误删前景中颜色接近的细节。

![按绿色色度、单个 RGB 值与亮度两端分别移除色块](./assets/diagram.svg)

4. 按亮度抠像选`亮度键`。调高`最小亮度`移除暗部，调低`最大亮度`移除亮部。设为 0.15–0.90 可保留中间范围。

5. `最小亮度平滑`与`最大亮度平滑`分别柔化两端阈值。同一亮度下的不同色相都会受亮度键影响。
