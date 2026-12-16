---
name: inkscape-markers
title: "箭头位置与缩放"
description: "在路径起点、中间节点与终点附加可复用图形。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["箭头", "描边线型", "对象转化成箭头", "方向"]
sources:
  - title: "Inkscape · 入门指南 · Markers"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/markers.html"
  - title: "Inkscape · 1.4.2 源码 · marker-combo-box.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/marker-combo-box.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 箭头位置与缩放

在路径起点、中间节点与终点附加可复用图形。

1. 在**对象 → 填充与描边 → 描边线型**使用三个**箭头**选择框设置起点、中间与终点。中间箭头位于内部顶点。

2. 展开箭头控件调整尺寸和参照偏移。联动宽高可等比缩放，启用随描边缩放可跟随线宽。

![箭头位置与缩放 · 终点箭头 · 中间箭头 · 反转方向](./assets/controls.svg)

3. 自动方向会跟随切线。**路径 → 反向**交换起止位置，影响有方向的箭头。

4. 对自定义图形的副本执行**对象 → 对象转化成箭头**。将生成的文档箭头应用到路径并调整参照位置。
