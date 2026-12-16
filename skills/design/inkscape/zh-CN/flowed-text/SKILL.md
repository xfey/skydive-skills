---
name: inkscape-flowed-text
title: "文字填充图形与回避区域"
description: "让段落在可编辑边界中重排，或保留当前分行。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["浮动文本", "文字填充图形", "文字回避图形", "从图形填充脱离"]
sources:
  - title: "Inkscape · 入门指南 · Flowing Text into a Frame"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/flowing-text-into-frame.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 文字填充图形与回避区域

让段落在可编辑边界中重排，或保留当前分行。

1. 用**文本工具 (T)** 单击建立手动换行的文字，拖出框则自动换行。改变框尺寸会重新分行。

2. 选中已有文字和图形，执行**文字 → 文字填充图形**（**⌥W**，**Alt+W**）。用 **N** 编辑图形可让文字重排。

![文字填充图形与回避区域 · 手动换行 · 文字填充图形 · 文字回避图形](./assets/controls.svg)

3. 选择浮动文本与要绕开的图形，执行**文字 → 文字回避图形**。可用面积缩小后留意文字溢出。

4. **从图形填充脱离**（**⇧⌥W**，**Shift+Alt+W**）移除框约束。**转换为文字**按可见分行保留普通文字。先处理溢出内容。
