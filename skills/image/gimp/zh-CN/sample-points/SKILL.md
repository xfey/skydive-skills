---
name: gimp-sample-points
title: "颜色拾取与实时采样点"
description: "固定图像坐标，对比单层颜色与可见合成色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["采样点", "颜色拾取", "位样合并", "RGB", "工作区"]
sources:
  - title: "GIMP 3.0 — Sample Points Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-sample-point-dialog.html"
  - title: "GIMP 3.0 — Color Picker"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-color-picker.html"
---

# 颜色拾取与实时采样点

拾色只取一次，采样点会随图层和效果的变化更新读数。

`窗口 > 可停靠对话框 > 采样点`

1. 按住 **Cmd**（Windows/Linux 为 **Ctrl**）从标尺拖到画面，在目标像素处松开固定坐标。
2. 再放一个不同明暗的点。从每个点的菜单选择 RGB 或其他读数格式。
3. 在对话框菜单切换**位样合并**，对比可见合成与活动图层。

![拾取像素 · 固定采样点 · RGB 读数](./assets/diagram.svg)

4. 单次取色按 **O**。开启平均取样并调大半径，可减少孤立噪点对读数的影响。
5. 用颜色拾取工具拖动采样点可移位，拖回标尺即可删除。
