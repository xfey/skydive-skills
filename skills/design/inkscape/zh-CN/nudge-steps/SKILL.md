---
name: inkscape-nudge-steps
title: "微移步长与屏幕像素"
description: "切换固定绘图步长与随缩放变化的精细定位。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择工具", "步进", "微移", "屏幕像素"]
sources:
  - title: "Inkscape · 入门指南 · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 源码 · select-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/select-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 微移步长与屏幕像素

切换固定绘图步长与随缩放变化的精细定位。

1. 用 **S** 选中对象，按方向键移动设定距离，初始为 2 px。**Shift+方向键**移动十个步长。

2. **⌥+方向键**（**Alt+方向键**）移动一个屏幕像素。按标准比例，在 400% 缩放时相当于四分之一个绘图像素。

![微移步长与屏幕像素 · 文档单位 · 屏幕像素 · 微移距离](./assets/controls.svg)

3. 加按 **Shift** 移动十个屏幕像素。放大画布可缩小每次屏幕微移对应的文档距离。

4. 在**首选项 → 行为 → 步进 → 方向键移动距离**修改固定步长。同页还可设置旋转捕捉周期与内外偏移距离。
