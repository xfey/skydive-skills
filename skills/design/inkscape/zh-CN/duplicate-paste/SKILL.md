---
name: inkscape-duplicate-paste
title: "创建副本、原地粘贴与传递样式"
description: "复用坐标、尺寸或外观，保持几何形状相互独立。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["创建副本", "原地粘贴", "粘贴样式", "粘贴尺寸"]
sources:
  - title: "Inkscape · 入门指南 · Copying and Duplicating Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/copy-and-duplicate.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 创建副本、原地粘贴与传递样式

复用坐标、尺寸或外观，保持几何形状相互独立。

1. 按 **⌘D**（**Ctrl+D**）在原对象正上方创建副本。副本立即被选中，剪贴板内容不变。

2. 按 **⌘C**（**Ctrl+C**）复制。用 **⌥⌘V**（**Ctrl+Alt+V**）原地粘贴，在目标图层保留源坐标。

![创建副本、原地粘贴与传递样式 · 创建副本 · 粘贴样式 · 粘贴尺寸](./assets/controls.svg)

3. 选中目标，按 **⇧⌘V**（**Ctrl+Shift+V**）粘贴样式。填充、描边等样式属性可能同时改变。

4. 在**编辑 → 粘贴**中选择粘贴尺寸、宽度或高度。使用分别粘贴选项可逐个调整目标尺寸，避免按整体边界缩放。
