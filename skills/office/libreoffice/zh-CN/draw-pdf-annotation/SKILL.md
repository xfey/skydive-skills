---
name: libreoffice-draw-pdf-annotation
title: "Draw 批注与 PDF 页面标记"
description: "区分绘图中的审阅批注与输出在页面上的可见标记。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "批注", "PDF 注释", "标注"]
sources:
  - title: "Comments"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/04050000.html"
  - title: "线条"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05200000.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
---

# Draw 批注与 PDF 页面标记

在 Draw 打开 PDF 并选中页面。用`插入 > 批注`或 `⌘⌥C`（`Ctrl+Alt+C`）添加审阅说明。

1. 输入批注，将标记移到相关对象附近。通过`视图 > 批注`切换批注显示。

2. 需要出现在 PDF 页面上的标记可用绘图工具栏中的标注、线条或半透明矩形。

![批注 · 标注 · PDF](./assets/draw-pdf-annotation.svg)

3. 分别调整线条与填充。透明高亮下的内容仍可阅读和提取。

4. 保留 ODG 供讨论。Draw 形状作为页面图形导出。Writer 和 Calc 的**批注作为 PDF 的注释**选项不能保证 Draw 批注往返保留。
