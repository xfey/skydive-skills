---
name: inkscape-text-on-path
title: "沿路径排列与基线方向"
description: "保持文字可编辑，同时调整起点、所在侧与朝向。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["沿路径排列", "反向", "startOffset", "从路径脱离"]
sources:
  - title: "Inkscape · 入门指南 · Putting Text on a Path"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/putting-text-on-path.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 沿路径排列与基线方向

保持文字可编辑，同时调整起点、所在侧与朝向。

1. 用 **S** 选中普通文字和一条路径，执行**文字 → 沿路径排列**。原路径成为基线。

2. 用 **N** 编辑曲线。改变文字对齐方式，或在**编辑 → XML 编辑器**调整 textPath 元素的 startOffset 定位文字。超出可用长度的文字可能不可见。

![沿路径排列与基线方向 · 基线 · 沿路径排列 · 反向路径](./assets/controls.svg)

3. 单选基线，执行**路径 → 反向**切换方向和所在侧。用上下微调改变文字与曲线的距离。

4. 移除路径的描边和填充即可隐藏基线并保留关联。用**文字 → 从路径脱离**解除文字与路径的关联。
