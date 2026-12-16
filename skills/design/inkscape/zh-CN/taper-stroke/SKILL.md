---
name: inkscape-taper-stroke
title: "描边锥化的端点控制"
description: "在主体宽度之外，分别控制开放路径两端的收尖形状。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["描边锥化", "起始偏移", "末端偏移", "平滑"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-taperstroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-taperstroke.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 描边锥化的端点控制

在主体宽度之外，分别控制开放路径两端的收尖形状。

1. 在**路径 → 路径效果**添加**描边锥化**。选择子路径，设置未锥化部分的描边宽度。

2. 按 **N** 移动两个锥化控制柄。起始偏移和末端偏移决定两端过渡到主体宽度的位置。

![描边锥化的端点控制 · 主体宽度 · 末端偏移 · 两端锥化](./assets/controls.svg)

3. 分别调整起始与末端平滑。过渡短则收尖急，过渡长则宽度变化分布在更长的区段上。

4. 沿路径前进方向分别设置居中、左侧或右侧。**路径 → 反向**可交换实际起点和终点。
