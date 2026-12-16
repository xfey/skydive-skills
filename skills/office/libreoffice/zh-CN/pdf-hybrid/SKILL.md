---
name: libreoffice-pdf-hybrid
title: "混合 PDF 与内嵌 ODF 源文件"
description: "生成可阅读的 PDF，在 LibreOffice 中重新打开原生文档结构。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "混合 PDF", "内嵌 ODF", "可编辑 PDF"]
sources:
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
  - title: "导出为 PDF 格式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export.html"
---

# 混合 PDF 与内嵌 ODF 源文件

打开`文件 > 导出为 > 导出为 PDF`，切到常规页。

1. 启用**混合式 PDF (内嵌 ODF 文件)**。PDF 同时包含渲染页面和可编辑的 OpenDocument 文件。

2. PDF 阅读器显示渲染页面。LibreOffice 可用相应模块打开内嵌的 Writer、Calc、Impress 或 Draw 文档。

![混合式 PDF · PDF 阅读器 · LibreOffice](./assets/pdf-hybrid.svg)

3. 重新打开文档并编辑后，需要再次导出才能更新 PDF 页面。内嵌源文件通常会增大体积。

4. 内嵌源文件可能包含可见页面范围以外的内容。只发布页面时应取消该选项。
