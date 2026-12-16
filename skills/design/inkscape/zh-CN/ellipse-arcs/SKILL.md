---
name: inkscape-ellipse-arcs
title: "椭圆、弧与弦"
description: "保留椭圆参数并改变局部椭圆的闭合方式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["椭圆/圆弧工具", "弧", "弦", "扇形"]
sources:
  - title: "Inkscape · 入门指南 · Circles, Ellipses and Arcs"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/circles-ellipses-and-arcs.html"
  - title: "Inkscape · 1.4.2 源码 · arc-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/arc-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 椭圆、弧与弦

保留椭圆参数并改变局部椭圆的闭合方式。

1. 用**椭圆/圆弧工具 (E)** 拖绘。按 **Control**（**Ctrl**）约束比例，按 **Shift** 从中心绘制。

2. 在椭圆外拖动圆形端点得到扇形，在内部拖动得到开放弧。精确角度可输入起止值。

![椭圆、弧与弦 · 开放弧 · 弦闭合 · 扇形](./assets/controls.svg)

3. 弦模式直接连接两端，扇形将两端连到中心。开放弧即使填充跨过缺口，也没有闭合描边。

4. 移除填充即可检查实际描边。用恢复完整椭圆的按钮重置两端并保留半径。
