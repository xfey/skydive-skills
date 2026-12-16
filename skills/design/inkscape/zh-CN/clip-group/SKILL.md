---
name: inkscape-clip-group
title: "自裁剪群组"
description: "让边界对象在组内保持可见，并裁剪后加入的内容。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["设置剪裁组", "图层与对象", "裁剪路径", "群组"]
sources:
  - title: "Inkscape · 入门指南 · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 源码 · selection-chemistry.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/selection-chemistry.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 自裁剪群组

让边界对象在组内保持可见，并裁剪后加入的内容。

1. 选中用于定义边界的图形，右键选择**设置剪裁组**。选中几何成为内层组，供外层裁剪引用。

2. 按 **⇧⌘L**（**Ctrl+Shift+L**）打开**图层 → 图层与对象**，展开外层组找到内层边界组。

![自裁剪群组 · 边界组 · 并列内容 · 裁剪结果](./assets/controls.svg)

3. 把新内容拖入外层组，与内层组并列。新内容受边界裁剪，不扩大边界。

4. 编辑边界组内的图形可同步改变可见外观与裁剪范围。把内容放进内层组也会改变裁剪轮廓。
