---
name: inkscape-trace-single
title: "单次扫描的阈值与边缘检测"
description: "从选中位图提取剪影或边缘带。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["白描位图", "单次扫描", "亮度截断", "边缘检测", "颜色量化"]
sources:
  - title: "Inkscape · 入门指南 · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 源码 · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 单次扫描的阈值与边缘检测

从选中位图提取剪影或边缘带。

1. 选中图像，按 **⇧⌥B**（**Shift+Alt+B**）打开**路径 → 白描位图**。在**单次扫描**中选**亮度截断**，从约 0.45 开始，提高阈值纳入较亮像素。

2. 用**边缘检测**提取反差变化。调整边缘阈值以抑制微弱过渡。白描结果可能是带两条边界的边缘带。

![单次扫描的阈值与边缘检测 · 位图 · 亮度截断 · 边缘检测](./assets/controls.svg)

3. **颜色量化**先减少颜色再生成单次扫描。**自动白描**使用另一套拟合算法，提供误差与滤镜控制。

4. 先**更新预览**再**应用**。按 **S** 移开新路径即可看到下方原位图。
