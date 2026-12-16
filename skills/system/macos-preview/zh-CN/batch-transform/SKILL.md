---
name: macos-preview-batch-transform
title: "批量调整大小、旋转与翻转"
description: "在同一缩略图边栏中指定一组要处理的图像文件。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["在同一个窗口中打开一组文件", "调整大小", "水平翻转"]
sources:
  - title: "更改预览设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw5518ecc0/mac"
  - title: "裁剪、旋转图像或调整图像大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw2015/mac"
  - title: "键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/cpprvw0003/mac"
---

# 批量调整大小、旋转与翻转

在同一缩略图边栏中指定一组要处理的图像文件。

1. 在`预览 > 设置 > 图像`中选取**在同一个窗口中打开一组文件**。在“访达”中选中多张图像，一次打开。

2. 选取`显示 > 缩略图`。先点按一张缩略图再按 `⌘A`，确保选中的是文件。按住 `⌘` 点按可排除个别图像。

3. 选取`工具 > 调整大小`。处理不同尺寸时，选用**百分比**并勾选**比例缩放**，输入 50% 将各自宽高减半。要减少像素须勾选**重新采样图像**。

![边栏 · ⌘A  /  调整大小 · 50%  /  向右旋转 · ⌘R](./assets/diagram.svg)

4. 用**适合**指定共同的尺寸上限。联动宽高时，横向与纵向图像的最终尺寸可能不同。

5. 选中整组后，按 `⌘L` 或 `⌘R` 可同时旋转所选文件。`工具 > 水平翻转`交换左右，**垂直翻转**交换上下。

6. 编辑结果可能自动保存到原文件。要保留完整分辨率，请操作副本。若只想查看，按 `⌥⌘9` 让全部图像适合窗口，像素保持不变。
