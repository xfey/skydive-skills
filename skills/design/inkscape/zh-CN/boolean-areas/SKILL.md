---
name: inkscape-boolean-areas
title: "并集、差集、交集与互斥"
description: "根据运算对象的堆叠次序处理重叠填充区域。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["并集", "差集", "交集", "互斥"]
sources:
  - title: "Inkscape · 入门指南 · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 并集、差集、交集与互斥

根据运算对象的堆叠次序处理重叠填充区域。

1. 选择重叠路径。**路径 → 并集**（`⌘+`，`Ctrl++`）保留覆盖区域并去掉内部边界。若需计入描边宽度，先将描边转路径。

2. **差集**（**⌘−**，**Ctrl+−**）从下方路径减去上方路径。用 **Page Up/Down** 改变堆叠顺序即可交换运算对象。

![并集、差集、交集与互斥 · 并集 · 差集 · 互斥](./assets/controls.svg)

3. **交集**（`⌘*`，`Ctrl+*`）只保留共同区域。不相交时可能没有可见结果。

4. 对两条路径执行**互斥**（**⌘^**，**Ctrl+^**）会保留两侧非重叠部分，去掉中间交叠区。这些命令都会消耗原对象。
