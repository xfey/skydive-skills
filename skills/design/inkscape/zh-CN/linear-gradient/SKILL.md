---
name: inkscape-linear-gradient
title: "线性渐变与共用色标"
description: "为填充或描边设置渐变方向、色标偏移与重复方式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["渐变工具", "线性渐变", "色标", "重复"]
sources:
  - title: "Inkscape · 入门指南 · Creating Gradients"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-gradients.html"
  - title: "Inkscape · 1.4.2 源码 · gradient-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/gradient-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 线性渐变与共用色标

为填充或描边设置渐变方向、色标偏移与重复方式。

1. 用**渐变工具 (G)** 在工具栏选择线性渐变与填充或描边。从起色拖向终色。按 **Control**（**Ctrl**）约束角度。

2. 双击渐变线增加色标。选中相邻两色标按 **Shift+I** 在中间插入。逐个设置颜色与透明度。

![线性渐变与共用色标 · 渐变方向 · 色标偏移 · 反射](./assets/controls.svg)

3. 拖动中间色标或输入 0 到 1 的偏移值。**Shift+R** 反转渐变。**Shift 拖动**可分开重合的柄。

4. 用**重复**设置端点外的平铺或反射。启用渐变链接，可把色标修改传给使用同一定义的其他对象。
