---
name: inkscape-fracture-flatten
title: "庖丁拆解与投影切割"
description: "按全部交点分块，或仅移除被上层对象遮住的几何部分。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["庖丁拆解", "投影切割", "可见区域", "布尔运算"]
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

# 庖丁拆解与投影切割

按全部交点分块，或仅移除被上层对象遮住的几何部分。

1. 选中相互覆盖的填充图形，在**图层 → 图层与对象**查看顺序。若要保留原重叠关系供编辑，先创建副本。

2. **路径 → 庖丁拆解**（**⇧⌥F**，**Shift+Alt+F**）把图形分成独立区域，交叠部分也成为单独一块。

![庖丁拆解与投影切割 · 原始堆叠 · 庖丁拆解 · 投影切割](./assets/controls.svg)

3. **路径 → 投影切割**（**Shift+F**）裁去下方被遮住的部分，保留顶层可见轮廓。改变顶层对象会改变结果。

4. 移开一块即可看到新边界。两项运算按几何分区，重叠消失后透明度与混合效果可能改变。
