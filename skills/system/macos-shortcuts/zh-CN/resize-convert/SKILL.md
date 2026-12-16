---
name: macos-shortcuts-resize-convert
title: "调整图像大小与转换图像设置"
description: "分别设定像素尺寸、输出格式、质量与元数据。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["调整图像大小", "转换图像", "保留元数据"]
sources:
  - title: "操作连接 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda850ab0e1/7.0/mac/26"
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 调整图像大小与转换图像设置

分别设定像素尺寸、输出格式、质量与元数据。

1. 搜索**调整图像大小**并选择原图记号。选按宽度调整的模式，输入目标像素宽度。

2. 高度保留**自动**可维持宽高比。2400 × 1600 的图像缩到宽 1200 像素时，高度为 800 像素。

3. 若固定画框的比例不同，先按目标比例裁剪。同时指定宽高可能拉伸图像。

![来源 — 2400 × 1600 → 调整图像大小 — 1200 × 自动 → 转换图像 — 1200 × 800 JPEG](./assets/diagram.svg)

4. 添加**转换图像**并选取格式。展开 JPEG 设置质量，需要保留透明度时选 PNG。

5. 存储前检查**保留元数据**。点按输出记号，读取**宽度**或**高度**以查看调整后的尺寸。
