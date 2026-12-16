---
name: inkscape-effect-stack
title: "实时路径效果堆叠与固化"
description: "管理输入几何、效果顺序与最终路径转换。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["路径效果", "LPE", "效果顺序", "固化"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · livepatheffect-editor.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/livepatheffect-editor.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 实时路径效果堆叠与固化

管理输入几何、效果顺序与最终路径转换。

1. 选择路径，按 **⇧⌘7**（**Ctrl+Shift+7**）打开**路径 → 路径效果**，搜索并添加效果。可用项取决于对象类型。

2. 选中效果行，按 **N** 编辑效果柄。原节点和计算出的轮廓可能位于不同位置。

![实时路径效果堆叠与固化 · 源节点 · 角 · 偏移结果](./assets/controls.svg)

3. 用眼睛按钮停用某一步，重排行顺序改变后续效果的输入。先圆角再偏移与先偏移再圆角会产生不同角部。

4. 移除效果会舍弃该步作用。要把显示结果固化为普通路径，可在副本上执行**路径 → 对象转路径**（**⇧⌘C**，**Ctrl+Shift+C**）。
