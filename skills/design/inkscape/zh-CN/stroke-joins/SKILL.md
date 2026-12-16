---
name: inkscape-stroke-joins
title: "描边线端、交点与斜切限制"
description: "在描边宽度之外独立控制端点延伸与角部突出。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["描边线型", "线端", "交点", "斜切限制"]
sources:
  - title: "Inkscape · 入门指南 · Strokes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/strokes.html"
  - title: "Inkscape · 1.4.2 源码 · stroke-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/stroke-style.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 描边线端、交点与斜切限制

在描边宽度之外独立控制端点延伸与角部突出。

1. 打开**对象 → 填充与描边 → 描边线型**（**⇧⌘F**，**Ctrl+Shift+F**）。先指定描边颜色，再设宽度和单位。

2. 平头线端停在节点处。圆头和方头线端会在每个开放端点外延约半个描边宽度。

![描边线端、交点与斜切限制 · 线端延伸 · 圆连接 · 尖角连接](./assets/controls.svg)

3. 圆连接生成弧形外缘，斜面连接平切角部，尖角连接把两边延长到相交。

4. 夹角 θ 对应的斜切比为 **1 / sin(θ/2)**。超过限制时标准尖角改为斜面。提高限制可保留更锐的尖端。
