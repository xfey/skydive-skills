---
name: inkscape-export-area
title: "页面、绘图、选区与自定义导出"
description: "分别设定文件边界与参与渲染的重叠对象。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["导出", "页面", "文档", "选中对象范围", "自定义"]
sources:
  - title: "Inkscape · 入门指南 · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 源码 · export-single.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/export-single.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 页面、绘图、选区与自定义导出

分别设定文件边界与参与渲染的重叠对象。

1. 按 **⇧⌘E**（**Ctrl+Shift+E**）打开**文件 → 导出 → 单个文件**。选**页面**按页面边界输出，保留设计留白。

2. **文档**按可见绘图范围输出，包括页面外图形。**选中对象范围**采用所选对象的整体边界。

![页面、绘图、选区与自定义导出 · 页面区域 · 选区边界 · 自定义裁切](./assets/controls.svg)

3. 如果不希望输出穿过该矩形的其他图形，勾选**仅导出选中对象**。只设置区域仍可能包含重叠内容。

4. 用**自定义**指定精确范围。按所选单位输入坐标或宽高。查看预览后选择格式与文件名。
