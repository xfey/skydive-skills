---
name: macos-preview-frames-pages
title: "提取动画 GIF 帧与 TIFF 单页"
description: "展开多图像文件，单独保存静态画面并保留原文件。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["动画 GIF", "多页 TIFF", "从剪贴板新建"]
sources:
  - title: "查看动画 GIF 的帧 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1016/mac"
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
  - title: "转换图像文件类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1012/mac"
---

# 提取动画 GIF 帧与 TIFF 单页

展开多图像文件，单独保存静态画面并保留原文件。

1. 选取`显示 > 缩略图`（`⌥⌘2`），点按动画 GIF 文件名旁的箭头。每张子缩略图代表一帧静态画面。

2. 点按一帧，用 `↑` 或 `↓` 对比相邻帧。要按原速度播放，在“访达”中选择文件，按空格键使用“快速查看”。

3. 多页 TIFF 也可在该边栏显示各页。选取文件标题下的单页。单图像 TIFF 没有额外页面可展开。

![展开 · GIF 或 TIFF  /  选取 · 第 2 帧  /  拷贝 · 静态 PNG](./assets/diagram.svg)

4. 要提取整帧或整页，点按图像内部并按 `⌘A`。只需局部时，用**矩形选择**框选。按 `⌘C`，再用`文件 > 从剪贴板新建`（`⌘N`）。

5. 在新窗口中选取`文件 > 导出`，选择 PNG 获得无损静态图。若帧含透明区域，请检查 **Alpha** 选项。

6. 单张静态图不含 GIF 播放时序或 TIFF 其他页面。部分优化过的 GIF 在后续帧中仅保存变化区域。
