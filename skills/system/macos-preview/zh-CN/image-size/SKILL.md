---
name: macos-preview-image-size
title: "重新采样、分辨率与打印尺寸"
description: "区分图像的像素尺寸与预期打印尺寸，按需调整。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["调整大小", "重新采样图像", "比例缩放", "适合"]
sources:
  - title: "裁剪、旋转图像或调整图像大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw2015/mac"
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
  - title: "更改预览设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw5518ecc0/mac"
---

# 重新采样、分辨率与打印尺寸

区分图像的像素尺寸与预期打印尺寸，按需调整。

1. `工具 > 调整大小`显示尺寸和**分辨率**。在**宽度**和**高度**旁选择像素、实际长度单位或百分比。

2. 勾选**比例缩放**联动两个尺寸。**适合**预设指定外框，因此一边可能小于预设值。

3. 取消勾选**重新采样图像**可保留所有像素。此时更改分辨率会改变预期打印密度，常称为 DPI。打印宽度（英寸）等于像素宽度除以每英寸像素数。

![3000 像素 · 300 ppi  /  3000 像素 · 150 ppi  /  1500 像素 · 150 ppi](./assets/diagram.svg)

4. 在打印缩放为 100% 时，3000 像素宽的图像按 300 ppi 打印宽 10 英寸，按 150 ppi 打印宽 20 英寸。

5. 勾选**重新采样图像**才能更改像素数量。固定为 10 英寸时，150 ppi 只需 1500 个像素。减少像素会丢失细节。

6. 点按**好**前查看估算大小。用 `⌘I` 核对结果尺寸。缩放窗口不会改变这些尺寸。
