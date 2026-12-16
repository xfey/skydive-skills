---
name: inkscape-page-tool
title: "多页面与内容移动"
description: "在共用 SVG 画布上分别设置页面尺寸、名称和位置。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["页面工具", "多页面", "页面标签", "和页面一起移动对象"]
sources:
  - title: "Inkscape · 入门指南 · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 源码 · page-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/page-toolbar.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 多页面与内容移动

在共用 SVG 画布上分别设置页面尺寸、名称和位置。

1. 在工具箱选择**页面工具**。在空白画布拖出自定尺寸的新页面，或用新建页面按钮沿用当前尺寸。

2. 单击激活页面，拖动角控制柄调整尺寸，或在控制栏选规格。填写页面标签，便于在导出列表中识别。

![多页面与内容移动 · 新建页面 · 调整页面 · 连同对象移动](./assets/controls.svg)

3. 拖动页面前设置**和页面一起移动对象**。关闭后页面边框可在固定的图形上移动。

4. 用页面顺序控件调整输出先后，不受画布位置限制。各页共用一棵对象树，图形可以跨越页边界。
