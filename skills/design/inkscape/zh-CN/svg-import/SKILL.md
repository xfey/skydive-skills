---
name: inkscape-svg-import
title: "SVG 放置与新增页面"
description: "选择导入可编辑节点、新页面或封装的 SVG 图像。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["SVG导入", "可编辑对象", "页面", "图像元素"]
sources:
  - title: "Inkscape · 入门指南 · Importing other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-other-formats.html"
  - title: "Inkscape · 1.4.2 源码 · svg.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/svg.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# SVG 放置与新增页面

选择导入可编辑节点、新页面或封装的 SVG 图像。

1. 用**文件 → 导入**（**⌘I**，**Ctrl+I**）选择 SVG。选可编辑对象，将其几何导入当前文档树。

2. 用添加新页面选项保留独立页面矩形。用**页面工具**检查页面，两页会共用文档资源。

![SVG 放置与新增页面 · 可编辑对象 · 新页面 · 图像元素](./assets/controls.svg)

3. 以图像元素嵌入 SVG 可自包含放置。链接则保留外部文件。两种方式均不能在当前画布直接编辑内部节点。

4. 选择单独文档可独立编辑源文件。若仅需其中一部分，可在该文档选取所需几何再复制。
