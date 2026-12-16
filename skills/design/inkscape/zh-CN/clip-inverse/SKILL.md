---
name: inkscape-clip-inverse
title: "裁剪与反向裁剪"
description: "沿可编辑矢量边界隐藏外部或内部内容。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["设置裁剪", "设置反向裁剪", "神奇裁剪", "释放裁剪"]
sources:
  - title: "Inkscape · 入门指南 · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-powerclip.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powerclip.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 裁剪与反向裁剪

沿可编辑矢量边界隐藏外部或内部内容。

1. 把闭合图形放在内容上方。多个边界图形先组成群组，再与下方内容一起选中。

2. 执行**对象 → 裁剪 → 设置裁剪**（**⌘M**，**Ctrl+M**）。上方轮廓保留内部，颜色与描边粗细不决定边界。

![裁剪与反向裁剪 · 上层边界 · 保留内部 · 保留外部](./assets/controls.svg)

3. 要挖空内部，在同一子菜单选**设置反向裁剪(LPE)**。可在**路径 → 路径效果**中调整**神奇裁剪**。

4. 在**节点工具 (N)** 中启用裁剪路径编辑以移动边界节点。**对象 → 裁剪 → 释放裁剪**（**⌥M**，**Alt+M**）恢复裁剪图形。
