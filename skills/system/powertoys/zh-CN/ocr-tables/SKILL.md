---
name: powertoys-ocr-tables
title: "用文本提取程序将表格复制为制表符分隔的单元格"
description: "在完成 OCR 捕获前切换表格或单行识别方式。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["文本提取程序", "表格模式", "单行"]
sources:
  - title: "文本提取程序 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/text-extractor"
  - title: "OverlayPage.xaml.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/PowerOCR/PowerOCR/PowerOCRXAML/Views/OverlayPage.xaml.cs"
  - title: "TableTextFormatter.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/PowerOCR/PowerOCR.Core/Formatting/TableTextFormatter.cs"
---

# 用文本提取程序将表格复制为制表符分隔的单元格

在完成 OCR 捕获前切换表格或单行识别方式。

1. 启用 **PowerToys 设置 > 文本提取程序**，按 **Win+Shift+T**，在叠层选择与表格相符的 OCR 语言。

2. 在工具栏切换**表格**，或在叠层活动时按 **T**。该模式根据文字位置推断行和列。

3. 框选列间空隙对齐的完整行，避开表格标题。拖动时按住 **Shift** 可平移选框。

![模式 — T → 表格 → 剪贴板 — 制表符与换行 → 粘贴 — Ctrl + V](./assets/diagram.svg)

4. 松开鼠标，在电子表格单元格按 **Ctrl+V**。制表符分列，换行符分行。合并表头可能使识别出的列错位。

5. 对于自动换行的正文，关闭表格模式，按 **S** 切换**单行**。两者均关闭时保留常规识别的换行。
