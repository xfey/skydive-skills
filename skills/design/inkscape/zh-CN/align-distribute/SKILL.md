---
name: inkscape-align-distribute
title: "对齐基准与等距分布"
description: "固定对齐基准，分布不同宽度的对象并设置最小间距。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["对齐与分布", "相对于", "等距", "去除重叠"]
sources:
  - title: "Inkscape · 入门指南 · Align and Distribute"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/align-and-distribute.html"
  - title: "Inkscape · 1.4.2 源码 · align-and-distribute.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/align-and-distribute.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 对齐基准与等距分布

固定对齐基准，分布不同宽度的对象并设置最小间距。

1. 按 **⇧⌘A**（**Ctrl+Shift+A**）打开**对象 → 对齐与分布**。在**相对于**中选择页面、选取范围、最初或最近选中对象。

2. 选择边缘或中心轴。将选取项视为群组后再与页面对齐，可保留内部相对位置。

![对齐基准与等距分布 · 共用边线 · 间距相等 · 去除重叠](./assets/controls.svg)

3. 三个以上对象可按中心等距分布，或让空隙相等。固定两端外边缘时，间距为**（总跨度 − 宽度之和）/（数量 − 1）**。

4. 在**去除重叠**中按像素指定横纵最小间距并执行。计算使用边界框，也会计入不规则轮廓周围的空白。
