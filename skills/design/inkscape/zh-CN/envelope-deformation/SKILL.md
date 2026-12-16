---
name: inkscape-envelope-deformation
title: "曲线封套边界"
description: "使用四条独立的边界曲线控制形变。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["封套变形", "弯折路径", "LPE", "边界曲线"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-envelope.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-envelope.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 曲线封套边界

使用四条独立的边界曲线控制形变。

1. 在**路径 → 路径效果**中添加**封套变形**。效果提供上、右、下、左四条独立弯折路径。

2. 启用上下两条路径。单击一条边界旁的编辑按钮，用 **N** 拖动区段使该边弯曲。

![曲线封套边界 · 四条边 · 顶端弯折路径 · 曲线封套](./assets/controls.svg)

3. 启用左右两条路径进行横向塑形。相接角点的位置应保持一致，减少角部折叠。

4. 将已复制路径粘贴到单独一侧，复用精确轮廓。可仅重置该侧以单独排查畸变。
