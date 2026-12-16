---
name: inkscape-group-editing
title: "群组内编辑与分离"
description: "单独编辑同组成员，或在保留群组的情况下分离子对象。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["群组", "解散群组", "进入群组", "从组中分离选中对象"]
sources:
  - title: "Inkscape · 入门指南 · Grouping Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/grouping.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 群组内编辑与分离

单独编辑同组成员，或在保留群组的情况下分离子对象。

1. 选取同级对象并按 **⌘G**（**Ctrl+G**）组成群组。群组可统一变换，并承载不透明度、蒙版或裁剪。

2. 用 **S** 双击群组进入。新绘制的对象加入当前组。双击空白画布退出一级。

![群组内编辑与分离 · 群组 · 组内编辑 · 分离成员](./assets/controls.svg)

3. 选中子对象，执行**对象 → 从组中分离选中对象**将其提升一级，其余成员继续成组。

4. 按 **⇧⌘G**（**Ctrl+Shift+G**）解散一级群组。成员相互重叠时，解除群组可能改变整体合成效果。
