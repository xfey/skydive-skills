---
name: inkscape-pattern-fill
title: "图案编辑器与平铺变换"
description: "独立于填充图形调整图案间隔、起始位置与尺寸。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["图案编辑器", "对象转化成图案", "间隙", "平铺偏移"]
sources:
  - title: "Inkscape · 入门指南 · Modifying Patterns"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/modifying-patterns.html"
  - title: "Inkscape · 1.4.2 源码 · pattern-editor.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/pattern-editor.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 图案编辑器与平铺变换

独立于填充图形调整图案间隔、起始位置与尺寸。

1. 打开**对象 → 填充与描边 → 填充**并选**图案**。选择库中图案或文档已有图案。

2. 在图案编辑器中联动 X、Y 缩放以保持比例，取消联动可单轴拉伸。用方向控件旋转平铺网格。

![图案编辑器与平铺变换 · 图案单元 · 平铺间隙 · 旋转](./assets/controls.svg)

3. 偏移改变重复起点，横纵间隙改变单元间距。用 **N** 在画布调整位置、旋转和缩放柄。

4. 用**对象 → 图案 → 对象转化成图案**（**⌥I**，**Alt+I**）制作自定义单元。**⇧⌥I**（**Shift+Alt+I**）可从图案还原单元图形。
