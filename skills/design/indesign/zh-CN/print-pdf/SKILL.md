---
name: indesign-print-pdf
title: "印刷 PDF 预设、PDF/X 颜色与透明度"
description: "选择拼合或保留实时透明度，传递出血设置并指定目标配置文件与输出意图。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["Adobe PDF（打印）", "PDF/X-1a", "PDF/X-4", "标记和出血", "透明度拼合器"]
sources:
  - title: "导出用于打印的 PDF"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/save-and-export/export-pdfs-for-printing.html"
  - title: "管理 PDF 预设"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/save-and-export/manage-pdf-presets.html"
  - title: "InDesign 中的 Adobe PDF 导出选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/save-and-export/adobe-pdf-export-options.html"
  - title: "制作可印刷的 PDF 文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-production-and-file-creation/produce-print-ready-pdf-files.html"
  - title: "为输出应用拼合器预设"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/apply-flattener-presets-for-output.html"
---

# 印刷 PDF 预设、PDF/X 颜色与透明度

PDF/X 标准约束颜色和透明度。标记、出血和页面范围仍按交付要求设置。

1. **导出**　按 `⌘E`（`Ctrl+E`）打开 `文件 > 导出`，选 Adobe PDF（打印）与 PDF/X 预设。常规中选页面可保留独立裁切框，需要把跨页合为一个 PDF 页面时选跨页。

2. **标准**　PDF/X-1a:2001 使用 CMYK 或专色印刷并拼合透明度。兼容性为 Acrobat 4（PDF 1.3）时在高级选择透明度拼合器预设。PDF/X-4 可保留实时透明度并支持受色彩管理的 RGB。

![PDF/X-1a:2001 · 拼合区域 · CMYK 与专色 · PDF/X-4 · 实时透明度 · 色彩管理](./assets/print-pdf.svg)

3. **标记和出血**　启用使用文档出血设置。仅添加要求的标记，裁切标记的位移至少等于出血量。包含辅助信息区会另行输出生产说明。

4. **输出**　指定目标 ICC 配置文件。转换为目标配置文件（保留数值）会保留同一空间的原生和未标记数值，转换其他空间及配置不匹配的已标记颜色。标准允许时，不转换颜色可保留源值。PDF/X 输出意图应对应目标印刷条件。
