---
name: inkscape-node-types
title: "尖端、平滑、对称与自动平滑节点"
description: "设置切线连续性与相邻区段的联动方式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["节点工具", "尖端节点", "平滑节点", "对称节点", "自动平滑节点"]
sources:
  - title: "Inkscape · 入门指南 · About Node Types"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-types.html"
  - title: "Inkscape · 1.4.2 源码 · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 尖端、平滑、对称与自动平滑节点

设置切线连续性与相邻区段的联动方式。

1. 用**节点工具 (N)** 选择节点。**Shift+C** 转成尖端节点，两柄方向独立。手动对齐后尖端节点也可呈平滑外观。

2. **Shift+S** 转成平滑节点。两柄保持共线，长度可不同，从而控制两侧不同的曲率。

![尖端、平滑、对称与自动平滑节点 · 尖端节点 · 平滑节点 · 对称节点](./assets/controls.svg)

3. **Shift+Y** 转成对称节点。拖动一柄时，另一柄同步保持等长和共线。

4. **Shift+A** 转成自动平滑节点。移动邻点可重算切线，直接编辑控制柄会退出自动拟合。
