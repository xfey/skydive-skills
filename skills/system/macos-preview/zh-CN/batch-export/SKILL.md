---
name: macos-preview-batch-export
title: "批量转换格式与多图合成 PDF"
description: "逐张输出转换后的文件，或将所选图像合成一份 PDF。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["导出所选图像", "质量", "预览中的所选内容"]
sources:
  - title: "转换图像文件类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1012/mac"
  - title: "打印 PDF 和图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw15175/mac"
  - title: "更改预览设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw5518ecc0/mac"
---

# 批量转换格式与多图合成 PDF

逐张输出转换后的文件，或将所选图像合成一份 PDF。

1. 在`预览 > 设置 > 图像`中选取**在同一个窗口中打开一组文件**。一起打开图像，选取`显示 > 缩略图`，点按缩略图并按 `⌘A`。

2. 选取`文件 > 导出所选图像`（部分版本会显示文件数量）。选取目标文件夹，若未显示格式控制，请展开**选项**。

3. 一次为全部输出设定**格式**。JPEG 可调**质量**，需保留透明度时选 PNG。确认目标位置后逐个写入文件。

![选中 · 3 个文件  /  导出 · 3 个 JPEG  /  打印 · 1 份 PDF](./assets/diagram.svg)

4. 若要合成一份 PDF，按阅读顺序排列并选中缩略图。按 `⌘P`，再选取**预览中的所选内容**。

5. 将`布局 > 每张页数`设为 1。在**预览**部分选取`缩放以适合 > 打印整个图像`，以保留所有边缘。

6. 在打印预览中核对页序，再选取`PDF > 保存为 PDF`。所得页面沿用打印对话框的纸张大小。
