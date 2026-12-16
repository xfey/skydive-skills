---
name: inkscape-trace-multicolor
title: "多次扫描与路径堆叠"
description: "控制位图白描的颜色量化、重叠方式与背景移除。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["白描位图", "多次扫描", "颜色", "堆叠", "删除背景"]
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

# 多次扫描与路径堆叠

控制位图白描的颜色量化、重叠方式与背景移除。

1. 选中图像，打开**路径 → 白描位图**（**⇧⌥B**，**Shift+Alt+B**）并选**多次扫描**。**颜色**量化色板，**灰度**用灰阶，**亮度分级**按多个阈值白描。

2. 增加**扫描**数可保留更多色调，也会增加路径。用较慢的自动白描选项比较不同颜色拟合算法。

![多次扫描与路径堆叠 · 量化色彩 · 堆叠扫描 · 分离区域](./assets/controls.svg)

3. 启用**堆叠**使区域重叠以减少接缝。关闭则区域相邻。**删除背景**会去掉最底层扫描，也可能移除需要的同色区域。

4. 在可用选项中调整斑点消除、平滑拐角与优化。应用后按 **⇧⌘G**（**Ctrl+Shift+G**）解散群组以单独编辑各层。
