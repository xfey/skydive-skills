---
name: macos-preview-pdf-crop
title: "PDF 裁剪边界与恢复"
description: "测量页面可见区域，了解边界外仍保留的内容。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["裁剪检查器", "矩形选择", "撤销裁剪"]
sources:
  - title: "裁剪或旋转 PDF · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11567/mac"
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
  - title: "复原 PDF 和图像的更改 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvwf4697c5a/mac"
---

# PDF 裁剪边界与恢复

测量页面可见区域，了解边界外仍保留的内容。

1. 用`显示 > 显示标记工具栏`（`⇧⌘A`）调出**矩形选择**。框住所需内容，拖移选框或调整四角。

2. 选取`工具 > 显示检查器`（`⌘I`），打开**裁剪检查器**。选取单位，在裁剪前查看选区尺寸。

3. 选取`工具 > 裁剪`（`⌘K`），或点按标记工具栏的**裁剪**。PDF 裁剪会更改页面可见边界。

![框选 · 保留内部  /  裁剪 · 隐藏页边  /  恢复 · 完整页面](./assets/diagram.svg)

4. 注意裁剪警告，边界外的内容可能只是隐藏，其他阅读器仍可显示。要永久移除文字，请在副本上用`工具 > 编校`。

5. 刚裁剪完可用`编辑 > 撤销裁剪`（`⌘Z`）。之后可选取`文件 > 复原到 > 浏览所有版本`，找到裁剪前的快照。

6. 按住 `⌥` 点按**恢复副本**，即可在另一份文件中取回原先的页面区域。
