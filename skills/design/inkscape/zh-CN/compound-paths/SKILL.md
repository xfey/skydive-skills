---
name: inkscape-compound-paths
title: "合并、分离与有限分解"
description: "分开独立区域，并控制内部孔洞是否随外轮廓保留。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["合并", "分离", "有限分解", "子路径"]
sources:
  - title: "Inkscape · 入门指南 · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 合并、分离与有限分解

分开独立区域，并控制内部孔洞是否随外轮廓保留。

1. **路径 → 合并**（**⌘K**，**Ctrl+K**）让多个子路径共用一个样式。重叠轮廓仍可用节点工具编辑。

2. 内嵌轮廓是否成孔由方向和填充规则决定。拆分前用 **N** 检查子路径。

![合并、分离与有限分解 · 复合路径 · 分离 · 有限分解](./assets/controls.svg)

3. **路径 → 分离**（**⇧⌘K**，**Ctrl+Shift+K**）让每条子路径独立。原来的孔可能成为盖在外形上的实心对象。

4. 用**路径 → 有限分解**（**⇧⌥⌘K**，**Ctrl+Shift+Alt+K**）分开不相连的部分，同时保留各自的孔。
