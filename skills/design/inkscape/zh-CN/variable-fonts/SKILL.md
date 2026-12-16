---
name: inkscape-variable-fonts
title: "可变字体与 OpenType 特征"
description: "调整连续字体轴，选择字体支持的替代字形。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["文字和字体", "可变字体", "OpenType", "Unicode字符"]
sources:
  - title: "Inkscape · 入门指南 · Styling Text"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/styling-text.html"
  - title: "Inkscape · 1.4.2 源码 · font-variations.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/font-variations.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 可变字体与 OpenType 特征

调整连续字体轴，选择字体支持的替代字形。

1. 用 **T** 选择文字范围，打开**文字 → 文字和字体**（**⇧⌘T**，**Ctrl+Shift+T**）。选择可变字体家族和初始样式。

2. 调整该字体提供的轴。字重 **wght**、字宽 **wdth** 和光学尺寸 **opsz** 的范围由字体定义。静态字形没有相应滑块。

![可变字体与 OpenType 特征 · 字重轴 · 字宽轴 · 连字](./assets/controls.svg)

3. 在预览中比较连字、数字样式和其他 OpenType 特征。只有所选字体实现的特征才会生效。

4. 应用后检查换行，字宽和字重可能改变字符步进。用**文字 → Unicode字符**插入所选字体中的编码字符。
