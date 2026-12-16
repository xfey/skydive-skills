---
name: inkscape-power-stroke
title: "神奇描边宽度控制点"
description: "沿可编辑中心线塑造可变宽度轮廓。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["神奇描边", "可变宽度", "偏移点", "插值"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-powerstroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powerstroke.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 神奇描边宽度控制点

沿可编辑中心线塑造可变宽度轮廓。

1. 从**路径 → 路径效果**添加**神奇描边**。按 **N** 在原节点旁显示菱形宽度点。

2. 沿路径拖动控制点调整位置，横向拖动调整局部粗细。**Shift 单击**菱形柄可输入数值。

![神奇描边宽度控制点 · 中心线 · 宽度点 · 插值轮廓](./assets/controls.svg)

3. 按 **Control** 单击宽度点（**Ctrl+单击**）增加控制点，再拖开。按 **Control+⌥** 单击（**Ctrl+Alt+单击**）删除一点。

4. 用**平滑类型**选择宽度之间的线性或平滑插值。另设两端线端完成轮廓。
