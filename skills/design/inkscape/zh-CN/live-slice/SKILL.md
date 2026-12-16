---
name: inkscape-live-slice
title: "实时切片线与分离部件"
description: "保留原轮廓，随时调整直线分割位置。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["切片", "LPE", "切片线", "允许变换"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-slice.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-slice.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 实时切片线与分离部件

保留原轮廓，随时调整直线分割位置。

1. 选中路径，在**路径 → 路径效果**中添加**切片**。按 **N** 显示横穿源图形的切片线。

2. 拖动任一端旋转切片线，拖中点同步移动两端。垂直与水平按钮可让切片线重新居中。

![实时切片线与分离部件 · 切片线 · 两块 · 再次分割](./assets/controls.svg)

3. 给生成的各块单独设样式。启用**允许变换**可重新定位各块，同时保留与切线的关系。

4. 再次添加切片可继续分割。逐行切换效果即可判断各边界由哪条切线产生。
