---
name: inkscape-deep-selection
title: "深层选择与重叠对象"
description: "深入群组、轮选遮挡对象，或选择手势经过的对象。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择工具", "Ctrl+单击", "Alt+单击", "触碰选择"]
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

# 深层选择与重叠对象

深入群组、轮选遮挡对象，或选择手势经过的对象。

1. 启用**选择工具 (S)**。按 **Control** 单击（**Ctrl+单击**）可选中嵌套群组内的子对象。加按 **Shift** 增减该对象，保留其余选择。

2. 在同一点反复 **⌥ 单击**（**Alt+单击**），逐层选取下方对象。**⌥ 滚轮**（**Alt+滚轮**）也可轮选。部分 Linux 窗口管理器会截获 Alt 手势。

![深层选择与重叠对象 · 群组成员 · 轮选下层 · 触碰选择](./assets/controls.svg)

3. 从空白处拖框可选取完全包含的对象。从图形上开始时按住 **Shift** 强制拉出选择框。

4. 无选中对象时，**⌥ 拖动**（**Alt+拖动**）会选取轨迹触及的对象。已有选择时，同一手势可从任意位置移动选中内容。
