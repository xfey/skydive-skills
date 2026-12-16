---
name: inkscape-perspective-envelope
title: "透视与四角变形"
description: "把矩形边界映射到透视或拉伸的四边形。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["透视/封套", "LPE", "角控制柄", "投影"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-perspective-envelope.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-perspective-envelope.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 透视与四角变形

把矩形边界映射到透视或拉伸的四边形。

1. 在**路径 → 路径效果**中添加**透视/封套**。按 **N** 显示四个角控制柄。

2. 选**透视**形成直线汇聚。收窄一边可使间距向该侧逐渐压缩。

![透视与四角变形 · 原网格 · 透视 · 封套](./assets/controls.svg)

3. 选**封套变形**在四角之间拉伸。可启用镜像移动以成对调整，避免对边交叉。

4. 按 **Control**（**Ctrl**）限制角点沿轴移动。按 **Control+⌥** 单击（**Ctrl+Alt+单击**）重置该角。
