---
name: inkscape-bend-path
title: "弯折路径与宽度映射"
description: "沿一条可编辑的骨架弯曲整个轮廓。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["弯折", "弯折路径", "宽度", "链接的路径"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-bendpath.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bendpath.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 弯折路径与宽度映射

沿一条可编辑的骨架弯曲整个轮廓。

1. 选中待变形图形，在**路径 → 路径效果**中添加**弯折**。弯折路径控制纵向轴线。

2. 单击**弯折路径**旁的画布编辑按钮，用 **N** 拖动区段或在骨架上增添节点，不改变源轮廓。

![弯折路径与宽度映射 · 原轮廓 · 弯折路径 · 弯折轮廓](./assets/controls.svg)

3. 把复制的曲线粘贴到参数中作为固定骨架，或用链接按钮跟随外部路径变化。

4. 沿骨架法向调整宽度。纵向图形启用**原始路径为垂直方向**。内弯发生折叠时减小宽度。
