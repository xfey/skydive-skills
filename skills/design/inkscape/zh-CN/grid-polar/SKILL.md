---
name: inkscape-grid-polar
title: "网格与圆周排列"
description: "按单元格对齐方式或椭圆上的角度排列独立对象。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["对齐与分布", "排列", "网格", "圆周", "极坐标"]
sources:
  - title: "Inkscape · 入门指南 · Align and Distribute"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/align-and-distribute.html"
  - title: "Inkscape · 1.4.2 源码 · polar-arrange-tab.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/polar-arrange-tab.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 网格与圆周排列

按单元格对齐方式或椭圆上的角度排列独立对象。

1. 打开**对象 → 对齐与分布**（**⇧⌘A**，**Ctrl+Shift+A**），选择网格排列。输入行数或列数确定容量。

2. 设置单元格尺寸与间距。用单元格对齐按钮统一小对象在较大单元格中的位置。

![网格与圆周排列 · 网格单元 · 椭圆锚点 · 旋转对象](./assets/controls.svg)

3. 在**圆周**中用最初或最近选中的椭圆作参照，或输入中心、半径及起止角度。两半径相等时得到圆形。

4. 选择边界框上的锚点或各对象旋转中心。启用**旋转对象**使方向随角位置变化，再执行排列。
