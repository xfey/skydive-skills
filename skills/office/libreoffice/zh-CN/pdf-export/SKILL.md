---
name: libreoffice-pdf-export
title: "PDF 页码范围、图像与大纲"
description: "指定输出页，压缩图像并保留文档导航。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "导出为 PDF", "图像压缩", "书签"]
sources:
  - title: "导出为 PDF 格式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
  - title: "PDF Export Links"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_links.html"
---

# PDF 页码范围、图像与大纲

选择`文件 > 导出为 > 导出为 PDF`打开 **PDF 选项**。直接导出会跳过该对话框。

1. 在常规页选择全部、指定页码范围（如 `2-5;8`）或当前选中内容（如支持）。

2. 线图适合无损压缩，照片可设 JPEG 质量。降低图像分辨率会对位图重新采样。

![范围 · 图像 · 大纲](./assets/pdf-export.svg)

3. 启用大纲导出可根据 Writer 大纲级别生成 PDF 书签。单纯加粗文字不会产生级别。

4. 在链接页设置外部链接的处理方式后导出。相对文件链接依赖目标文件夹结构。
