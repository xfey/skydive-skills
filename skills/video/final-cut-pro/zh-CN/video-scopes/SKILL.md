---
name: final-cut-pro-video-scopes
title: "波形、RGB 分量与矢量显示器"
description: "分别读取曝光、通道平衡和色度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["视频观测仪", "IRE", "矢量显示器"]
sources:
  - title: "Apple · 显示视频观测仪"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761cad58/mac"
  - title: "Apple · 波形监视器显示选项"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c9d9d/mac"
  - title: "Apple · 矢量显示器显示选项"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c9f95/mac"
  - title: "Apple · 检测超出色域的颜色"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vera31558f71/mac"
---

# 波形、RGB 分量与矢量显示器

波形保留图像的水平位置。矢量显示器用方向表示色相，用半径表示饱和度。

1. 选取“显示 > 在检视器中显示 > 视频观测仪”（**⌘7**）。在观测仪上方选布局，在各观测仪的设置菜单中选显示方式。

2. 波形监视器选“亮度”。SDR 下的 0 和 100 IRE 对应参考黑和参考白。边界处的平顶可能表示信号被削波。

![SDR 信号显示，亮度 · IRE、RGB 分量、矢量显示器](./assets/diagram.svg)

3. 选择 RGB 分量显示，在三个通道的对应位置比较已知中性区域。蓝色波形偏高说明该处蓝色偏多。

4. 按 **⌃⌘V** 显示矢量显示器。中性色集中在中心附近。可用肤色指示线判断色相方向，亮度另看波形。

5. 在检视器的“显示 > 范围检查”中选择“亮度”“饱和度”或“全部”，定位超出项目色彩空间范围的区域。
