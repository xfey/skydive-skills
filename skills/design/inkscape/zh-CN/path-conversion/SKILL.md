---
name: inkscape-path-conversion
title: "对象转路径与描边转路径"
description: "区分可编辑的中心线节点与包含描边宽度的外轮廓。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象转路径", "描边转路径", "节点工具", "轮廓"]
sources:
  - title: "Inkscape · 入门指南 · Editing Nodes on a Geometrical Shape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/objects-to-paths.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 对象转路径与描边转路径

区分可编辑的中心线节点与包含描边宽度的外轮廓。

1. 对参数化图形按 **⇧⌘C**（**Ctrl+Shift+C**）执行**路径 → 对象转路径**，图形专用控制柄变为路径节点。

2. 用 **N** 选取。描边仍是沿几何路径绘制的外观，宽度和交点仍可在填充与描边中调整。

![对象转路径与描边转路径 · 参数图形 · 中心线 · 描边轮廓](./assets/controls.svg)

3. 要让实际描边区域参与布尔运算，先设宽度、线端和交点，再按 **⌥⌘C**（**Ctrl+Alt+C**）执行**路径 → 描边转路径**。

4. 检查结果。有填充和描边时可能生成群组。要单独选择原描边的轮廓，先解散群组。
