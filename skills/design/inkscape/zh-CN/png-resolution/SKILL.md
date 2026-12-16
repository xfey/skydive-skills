---
name: inkscape-png-resolution
title: "PNG 尺寸、DPI 与透明度"
description: "计算位图尺寸并在导出时保留透明通道。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["PNG", "DPI", "图像大小", "RGBA"]
sources:
  - title: "Inkscape · 入门指南 · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 源码 · png-output.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/png-output.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# PNG 尺寸、DPI 与透明度

计算位图尺寸并在导出时保留透明通道。

1. 打开**文件 → 导出**（**⇧⌘E**，**Ctrl+Shift+E**），选择 PNG。先确定区域，再调整**图像大小**。

2. SVG 尺寸以 CSS 像素表示时，**输出像素 = 宽度 × DPI / 96**。480 px 在 192 DPI 下输出 960 像素。毫米尺寸先除以 25.4 再乘 DPI。

![PNG 尺寸、DPI 与透明度 · SVG 宽度 · 96 DPI · 192 DPI](./assets/controls.svg)

3. 输入目标像素宽度可联动更新高度和 DPI。即使尺寸准确，边界落在非整数像素上仍可能使直边发虚。

4. 透明背景需把背景色的 Alpha 设为零，并在 PNG 格式设置中选 RGBA。绘图中的不透明矩形仍会遮住背景。
