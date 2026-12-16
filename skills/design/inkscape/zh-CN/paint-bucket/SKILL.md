---
name: inkscape-paint-bucket
title: "可见区域填色与闭合缺口"
description: "把屏幕上的封闭区域转换成独立填充路径。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["油漆桶工具", "阈值", "闭合缺口", "扩张/收缩"]
sources:
  - title: "Inkscape · 入门指南 · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 源码 · flood-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/flood-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 可见区域填色与闭合缺口

把屏幕上的封闭区域转换成独立填充路径。

1. 选择**油漆桶工具 (U)**，单击可见区域内部。工具采样渲染像素，边界可来自多个对象。

2. 选择通道并调整阈值。容差越大，越能跨过色差，也更容易溢入邻区。

![可见区域填色与闭合缺口 · 开口 · 闭合缺口 · 扩张填充](./assets/controls.svg)

3. 用**闭合缺口**跨过窄缝。在**扩张/收缩**中输入小正值，使填充伸到边界描边下方。

4. 放大可提高白描精度，同时保持边界可见。新路径独立存在，之后不会随围合线条变化。
