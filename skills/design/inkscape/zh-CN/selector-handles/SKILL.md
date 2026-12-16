---
name: inkscape-selector-handles
title: "缩放、错切与旋转中心"
description: "切换控制柄组，独立于对象几何形状移动旋转中心。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择工具", "缩放", "错切", "旋转中心"]
sources:
  - title: "Inkscape · 入门指南 · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 源码 · modifiers.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/modifiers.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 缩放、错切与旋转中心

切换控制柄组，独立于对象几何形状移动旋转中心。

1. 用**选择工具 (S)** 单击。拖角控制柄缩放两轴，拖边控制柄缩放一轴。按 **Control**（**Ctrl**）保持比例，按 **Shift** 围绕中心缩放。

2. 在工具栏分别设置描边宽度、圆角、渐变和图案是否随对象缩放。

![缩放、错切与旋转中心 · 缩放控制柄 · 错切 · 外部旋转中心](./assets/controls.svg)

3. 再单击选中对象，拖弯角箭头旋转，拖边箭头错切。按 **Control**（**Ctrl**）按角度步长调整，通常为 15°。

4. 拖动十字标记设置旋转中心，也可放在边界框外。**Shift 单击**十字标记将其恢复到中心。
