---
name: inkscape-pdf-export
title: "PDF 页面、字体与滤镜栅格化"
description: "在保留可搜索文字与固定字形之间选择，并控制滤镜分辨率。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["PDF", "嵌入字体", "将文字转换为路径", "栅格化滤镜效果"]
sources:
  - title: "Inkscape · 入门指南 · Exporting a PDF File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-pdf.html"
  - title: "Inkscape · 1.4.2 源码 · cairo-renderer-pdf-out.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/cairo-renderer-pdf-out.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# PDF 页面、字体与滤镜栅格化

在保留可搜索文字与固定字形之间选择，并控制滤镜分辨率。

1. 用**文件 → 保存副本**（**⇧⌥⌘S**，**Ctrl+Shift+Alt+S**）选择 PDF。多页输出前用页面工具设置页面顺序和出血。

2. 选**嵌入字体**，在支持嵌入的情况下保留文字。**将文字转换为路径**可脱离字体保留轮廓，但失去普通文字搜索能力。

![PDF 页面、字体与滤镜栅格化 · PDF 页面 · 嵌入字体 · 文字轮廓](./assets/controls.svg)

3. LaTeX 选项从 PDF 省略文字并输出配套排版文件。两份文件需一起保留，供 LaTeX 文档引入。

4. 对 PDF 不支持的 SVG 效果启用**栅格化滤镜效果**。指定这些区域的分辨率，例如原尺寸印刷用 300 DPI。矢量路径仍可缩放。
