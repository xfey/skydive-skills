---
name: inkscape-fillet-chamfer
title: "角、圆角与倒角"
description: "用可调整的局部半径处理选定顶点的圆角或倒角。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["角", "圆角", "倒角", "半径"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-fillet-chamfer.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-fillet-chamfer.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 角、圆角与倒角

用可调整的局部半径处理选定顶点的圆角或倒角。

1. 在**路径 → 路径效果**中添加**角**。选**圆角**形成弧线，选**倒角**直线削切。反向模式可生成内凹角。

2. 用 **N** 沿区段拖动角柄。输入半径和单位可统一角部，使用百分比模式可按比例调整。

![角、圆角与倒角 · 尖角 · 圆角 · 倒角](./assets/controls.svg)

3. 只调整一部分时先启用**只改变选取的节点**，再输入统一数值。短边会限制相邻圆角的延伸距离。

4. 增加**倒角阶数**可形成多段折面，一阶为平直斜面。半径归零恢复尖角。
