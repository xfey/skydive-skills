---
name: macos-preview-clipboard-image
title: "从剪贴板新建与局部拷贝"
description: "将拷贝的区域或剪贴板中的截屏转为独立文稿。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["从剪贴板新建", "矩形选择", "粘贴"]
sources:
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
  - title: "选择并拷贝 PDF 中的文本 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1020/mac"
  - title: "转换图像文件类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1012/mac"
---

# 从剪贴板新建与局部拷贝

将拷贝的区域或剪贴板中的截屏转为独立文稿。

1. `文件 > 从剪贴板新建`（`⌘N`）根据兼容的图像或 PDF 数据创建未命名文稿。仅选择纯文本无法生成图像。

2. 要提取 PDF 的局部，用`工具 > 矩形选择`框选区域并按 `⌘C`。**文本选择**拷贝的是字符。

3. 在图像上按 `⇧⌘A` 调出标记工具栏，选用选择工具并拷贝。按 `⌘N` 即可保留原画布。

![选区 · 拖移  /  拷贝 · ⌘C  /  新建 · ⌘N](./assets/diagram.svg)

4. `⌘V` 会粘贴到当前图像。先拖移粘贴的对象并调整大小，再点按其他位置以确定位置。

5. 若不想生成截屏文件，按 `⌃⇧⌘4` 框选屏幕区域，回到“预览”按 `⌘N`。整个屏幕可用 `⌃⇧⌘3`。

6. 用`文件 > 导出` → **PNG** 保存带透明度的像素图像。若注解需保留可编辑状态，先转为 PDF 再添加标记。
