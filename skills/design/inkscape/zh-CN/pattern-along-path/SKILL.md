---
name: inkscape-pattern-along-path
title: "沿路径分布的图案与间隔"
description: "用重复、拉伸和偏移控制一条路径沿另一条路径的分布。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["沿路径分布的图案", "间距", "法向偏移", "切向偏移"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-patternalongpath.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-patternalongpath.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 沿路径分布的图案与间隔

用重复、拉伸和偏移控制一条路径沿另一条路径的分布。

1. 按 **⌘C**（**Ctrl+C**）复制图案路径。选中导向路径，添加**路径 → 路径效果 → 沿路径分布的图案**，粘贴到**图样来源**。

2. 选择单个或重复，拉伸模式会调整长度以填满导向路径。纵向原稿可开启图案垂直选项。

![沿路径分布的图案与间隔 · 图样来源 · 重复 · 沿路径分布](./assets/controls.svg)

3. 设置横跨路径的宽度及副本间距。负间距可重叠副本，重叠上限为图案宽度的 90%。

4. 用切向偏移沿路径移动序列，用法向偏移横向移动。急弯内侧可能挤在一起。
