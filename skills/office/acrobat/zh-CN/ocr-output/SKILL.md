---
name: acrobat-ocr-output
title: "OCR 输出模式与批量识别"
description: "按检索、保留扫描原貌或重建可编辑内容选择 OCR 输出。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["识别文本", "可搜索的图像", "可编辑的文本和图像", "OCR"]
sources:
  - title: "识别扫描文档中的文本"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
  - title: "已扫描 PDF 设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/scanned-pdf-settings.html"
  - title: "编辑扫描的文档"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/edit-scans.html"
---

# OCR 输出模式与批量识别

按检索、保留扫描原貌或重建可编辑内容选择 OCR 输出。

1. 在`所有工具 > 扫描和 OCR`的**识别文本**下选**在此文件中**。指定页段并打开**设置**，按印刷内容设**文档语言**，在**输出**选 PDF 类型。三种模式要求输入至少为 72 dpi。

2. **可搜索的图像**保留可见扫描图并增加隐藏检索文本，可纠偏或缩减采样。**可搜索的图像（精确）**在原图后增加文本，适合要保留原始像素的页面。

![可搜索的图像 → 图像和文本层 · 精确 → 原始像素 · 可编辑 → 文字与对象](./assets/ocr-output.svg)

3. **可编辑的文本和图像**重建文字与图形，字形和行尾可能变化。点**识别文本**，再按 `⌘F`（Windows `Ctrl+F`）查找有辨识度的词。

4. 批处理选**在多个文件中 > 添加文件**。先在**输出选项**设文件夹及命名，再设识别参数。主要语言或输出要求不同时分批处理。
