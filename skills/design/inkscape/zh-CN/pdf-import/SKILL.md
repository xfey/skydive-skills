---
name: inkscape-pdf-import
title: "PDF 页面、字体替换与导入模式"
description: "为导入的 PDF 指定页面框、文字处理方式与可编辑程度。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["PDF 导入设置", "内部导入", "Cairo", "字体替换"]
sources:
  - title: "Inkscape · 入门指南 · Importing other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-other-formats.html"
  - title: "Inkscape · 1.4.2 源码 · pdf-input.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/pdfinput/pdf-input.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# PDF 页面、字体替换与导入模式

为导入的 PDF 指定页面框、文字处理方式与可编辑程度。

1. 用**文件 → 打开**（**⌘O**，**Ctrl+O**）打开 PDF。在 **PDF 导入设置**中选页面和剪切框。裁剪框外的可打印内容可能被隐藏。

2. 要编辑对象时选择**内部导入**。检查字体列表，按需保留字体名、替换为已安装字体或把文字绘制成图形。

![PDF 页面、字体替换与导入模式 · 页面范围 · 可编辑文字 · 字形轮廓](./assets/controls.svg)

3. 嵌入图像便于迁移。提高渐变曲面近似精度可能生成更多几何对象。

4. 需要比较外观时可试用 Cairo 导入选项（简中标签为**创建**）。文字可能成为可复用字形轮廓，复杂内容可能栅格化，因而限制文字编辑。
