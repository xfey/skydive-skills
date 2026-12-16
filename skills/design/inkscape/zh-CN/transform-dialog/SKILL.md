---
name: inkscape-transform-dialog
title: "数值变换与矩阵"
description: "按指定距离移动、分别缩放各对象或编辑仿射变换系数。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["变换", "相对移动", "缩放", "矩阵"]
sources:
  - title: "Inkscape · 入门指南 · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 源码 · transformation.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/transformation.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 数值变换与矩阵

按指定距离移动、分别缩放各对象或编辑仿射变换系数。

1. 按 **⇧⌘M**（**Ctrl+Shift+M**）打开**对象 → 变换**。在**移动**中开启**相对移动**输入位移，关闭后输入坐标。

2. 在**缩放**中选择长度单位或百分比。开启等比例缩放，输入 125% 即放大到 1.25 倍。

![数值变换与矩阵 · 相对移动 · 缩放 125% · 仿射矩阵](./assets/controls.svg)

3. 勾选**单独应用到每一个对象**，各对象围绕自身中心缩放或旋转。取消勾选可变换整体布局。

4. 在**矩阵**中，SVG 系数满足 **x′ = ax + cy + e**、**y′ = bx + dy + f**。选**编辑当前矩阵**直接修改原变换，避免叠加。
