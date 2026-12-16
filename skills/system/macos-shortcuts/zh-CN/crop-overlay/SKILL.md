---
name: macos-shortcuts-crop-overlay
title: "裁剪图像锚点与叠放图像的位置"
description: "设定裁剪矩形，分别指定前景图与背景图。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["裁剪图像", "叠放图像", "位置"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 裁剪图像锚点与叠放图像的位置

设定裁剪矩形，分别指定前景图与背景图。

1. 添加**裁剪图像**，点按位置栏，选择中心或角落作为锚点，再以像素填写宽度和高度。

2. 自定义位置时，以左上角为原点设置起始坐标。裁剪会舍弃矩形外的区域。

3. 添加**叠放图像**。在叠放参数中将第一张图指定为前景，第二张指定为底图。

![裁剪图像 — 居中 • 600 × 600 → 叠放图像 — 前景叠在底图上 → 位置 — 右下角](./assets/diagram.svg)

4. 启用**显示图像编辑器**可在运行时拖移、缩放叠图。关闭后可设置固定位置参数以便重复运行。

5. 指定位置与大小后，用**快速查看**检查合成图。前景透明区域会显露下方底图。
