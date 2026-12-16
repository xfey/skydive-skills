---
name: inkscape-clone-original
title: "克隆原始路径与属性"
description: "复用指定的源对象数据，同时保留独立的后续效果堆叠。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["克隆原始路径", "链接项目", "CSS属性", "属性"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-clone-original.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-clone-original.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 克隆原始路径与属性

复用指定的源对象数据，同时保留独立的后续效果堆叠。

1. 按 **⌘C**（**Ctrl+C**）复制源对象。选择接收路径，在**路径 → 路径效果**添加**克隆原始路径**，在**链接项目**中链接剪贴板对象。

2. 选择使用源对象应用 LPE 前或后的图形。**无图形**可复制属性并保留接收对象自身轮廓。

![克隆原始路径与属性 · 源图形 · 链接项目 · 局部效果](./assets/controls.svg)

3. 用逗号分隔属性名或 CSS 属性，如 fill 和 stroke。需要本地控制的属性留在列表之外。

4. 启用**允许变换**以独立定位。在克隆行之后添加效果，使其作用于链接得到的图形。
