---
name: inkscape-document-scale
title: "文档单位与 SVG 比例"
description: "区分页面物理尺寸、标尺单位与 viewBox 坐标范围。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["文档属性", "显示单位", "viewBox", "页面比例"]
sources:
  - title: "Inkscape · 入门指南 · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 文档单位与 SVG 比例

区分页面物理尺寸、标尺单位与 viewBox 坐标范围。

1. 按 **⇧⌘D**（**Ctrl+Shift+D**）打开**文件 → 文档属性**，选择纸张规格或用物理单位输入宽度和高度。

2. 用显示单位控制标尺和工具栏的读数。只更换显示单位时，原有路径坐标保持不变。

![文档单位与 SVG 比例 · 100 毫米 · 400 个单位 · 贴合选区](./assets/controls.svg)

3. 比较 SVG 宽度与 viewBox 宽度。100 mm 对应 400 个用户单位时，横向每毫米为 4 个单位。纵向使用相同比例可保持等比。

4. 页面尺寸固定时修改 viewBox 会改变现有坐标对应的物理尺寸。要让页面贴合选中内容，可按 **⇧⌘R**（**Ctrl+Shift+R**）。
