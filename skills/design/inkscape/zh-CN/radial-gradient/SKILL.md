---
name: inkscape-radial-gradient
title: "径向渐变焦点与椭圆半径"
description: "让亮部偏离几何中心并控制颜色衰减。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["渐变工具", "径向渐变", "焦点", "半径"]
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

# 径向渐变焦点与椭圆半径

让亮部偏离几何中心并控制颜色衰减。

1. 选择**渐变工具 (G)**、径向模式和目标颜色通道。从预期中心拖向外半径。

2. 移动中心柄平移渐变。拖任一外柄可改变对应轴长度并旋转椭圆。

![径向渐变焦点与椭圆半径 · 中心 · 双半径 · 偏移焦点](./assets/controls.svg)

3. 按 **Shift** 拖开与中心重合的焦点。首色标从偏心位置开始，外椭圆保持固定。

4. 在任一半径上选择中间色标调整共同的过渡。需要淡出时降低末色标的透明通道值，保留颜色。
