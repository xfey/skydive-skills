---
name: pixelmator-pro-hdr-depth
title: "16 位色彩、HDR 载入与 EDR 预览"
description: "区分通道精度和高光显示余量，选择保留 HDR 的输出格式。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["HDR", "EDR", "16 位", "HEIC"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中更改图像的色彩深度"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa0ae0513d/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Working with HDR content in Pixelmator Pro"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-content-in-pixelmator-pro"
---

# 16 位色彩、HDR 载入与 EDR 预览

1. 在“图像 > 色彩深度”中选“16 位/通道”以进行精细调整。8 位和 16 位整数通道分别有 256 和 65,536 个编码值。

2. 处理 HDR 原片时，按 ⌘ 加逗号打开“Pixelmator Pro > 设置 > 通用”，启用载入 HDR 内容。已按 SDR 载入的文件需重新打开。

3. 用工具栏中的 HDR 按钮切换编辑模式。提高位深可减小舍入误差，HDR 则允许高光超出 SDR 参考白。

![8 位渐变 / 16 位渐变 / HDR 高光](./assets/diagram.svg)

4. 显示器的扩展动态范围（EDR）决定可见高光余量。在“通用”中查看兼容提示，必要时在外接显示器上开启 HDR。

5. 启用 HDR 后用“文件 > 导出”（⌘E）。HDR HEIC 适合 Apple 工作流程，HDR JPEG 兼顾 SDR 和 HDR 显示，HDR AVIF 需要兼容的查看器。

6. 归档可用 HDR PNG，合成可用 OpenEXR。开启 HDR 载入后重新打开导出文件，分辨是 SDR 预览还是高光数据丢失。
