---
name: inkscape-svg-font-editor
title: "SVG 字体编辑器的字形与字距对"
description: "将轮廓映射到 Unicode，调整字形步进宽度与字偶间距。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["SVG字体编辑器", "字形", "字距", "Unicode"]
sources:
  - title: "Inkscape · 入门指南 · Creating Custom Fonts"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-custom-fonts.html"
  - title: "Inkscape · 1.4.2 源码 · svg-fonts-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/svg-fonts-dialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# SVG 字体编辑器的字形与字距对

将轮廓映射到 Unicode，调整字形步进宽度与字偶间距。

1. 打开**文字 → SVG字体编辑器**。添加字体并设置字族与全局度量。用**设置画布**建立与度量对齐的绘制区域。

2. 在**字形**中添加新字形并指定 Unicode 字符。准备一条路径，用 **⌘K**（**Ctrl+K**）合并分开的轮廓以保留字腔。

![SVG 字体编辑器的字形与字距对 · 字形轮廓 · 步进宽度 · 字距对](./assets/controls.svg)

3. 选中轮廓，用**获取曲线**替换字形。设置步进宽度以确定下一字形的位置，不受当前可见边界限制。

4. 在**字距**中选择两个字形，添加字距对，在示例文本中调整字距值。SVG 字体定义需要转换后才能作为普通桌面字体安装。
