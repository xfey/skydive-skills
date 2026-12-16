---
name: inkscape-measure-tool
title: "测量交点与标注尺寸"
description: "读取交点间距，将测量结果保留为可编辑图形。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["测量工具", "比例", "交点", "尺寸标注"]
sources:
  - title: "Inkscape · 入门指南 · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 源码 · measure-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/measure-toolbar.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 测量交点与标注尺寸

读取交点间距，将测量结果保留为可编辑图形。

1. 启用**测量工具 (M)**，拖出穿过多个对象的基线。松开后仍可移动两端。按 **Control**（**Ctrl**）约束角度。

2. 在工具栏选择单位与精度。比例为 200% 时，距离读数加倍，不改变图形尺寸。

![测量交点与标注尺寸 · 总长度 · 交点 · 尺寸线](./assets/controls.svg)

3. 切换中间交点和隐藏交点的显示，区分总跨度与可见轮廓之间的距离。

4. 用工具栏从交点生成参考线，或把测量结果转换为对象。转换后的标注保留当前数值，几何变化后需要更新。
