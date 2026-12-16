---
name: inkscape-dash-patterns
title: "虚线序列、相位与缩放"
description: "控制虚线的重复长度和起始位置。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["线型", "虚线偏移", "自定义", "圆头线端"]
sources:
  - title: "Inkscape · 入门指南 · Strokes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/strokes.html"
  - title: "Inkscape · 1.4.2 源码 · dash-selector.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/dash-selector.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 虚线序列、相位与缩放

控制虚线的重复长度和起始位置。

1. 在**对象 → 填充与描边 → 描边线型 → 线型**中选预设，或选**自定义**交替输入实线和空隙长度。

2. 序列 **4 2 1 2** 每九个图案单位重复长线、空隙、短线、空隙。奇数项序列需要重复两遍才恢复相位。

![虚线序列、相位与缩放 · 实线与空隙 · 偏移 · 圆头线端](./assets/controls.svg)

3. 改变偏移量使虚线沿路径滑动，不移动节点。反转路径会交换图案起算端。

4. 圆头线端从两侧各占用半个描边宽度的空隙。精确控制可见长度时用平头，并在改线宽时检查虚线同步缩放。
