---
name: inkscape-rectangle-radii
title: "矩形圆角与缩放"
description: "独立控制矩形尺寸与横纵圆角半径。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["矩形工具", "Rx", "Ry", "圆角"]
sources:
  - title: "Inkscape · 入门指南 · Squares and Rectangles"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/squares-and-rectangles.html"
  - title: "Inkscape · 1.4.2 源码 · rect-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/rect-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 矩形圆角与缩放

独立控制矩形尺寸与横纵圆角半径。

1. 用**矩形工具 (R)** 拖绘。按 **Control**（**Ctrl**）限制为正方形或整数比例，按 **Shift** 从中心绘制。

2. 拖方形控制柄改变尺寸。向下拖圆形控制柄，再横向拖另一个圆柄以分开两轴半径。

![矩形圆角与缩放 · 尺寸控制柄 · 等半径 · 独立半径](./assets/controls.svg)

3. 输入 **Rx** 和 **Ry**。两值相等时为正圆角，各轴有效半径上限为对应边长的一半。

4. 用圆角改直角按钮清除圆角。用 **S** 调整尺寸时，关闭圆角缩放可在不同尺寸下保留原半径。
