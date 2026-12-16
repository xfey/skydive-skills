---
name: inkscape-page-bleed
title: "页边距与出血"
description: "分别设置裁切线内的对齐范围与线外的出血区域。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["页面工具", "页边距", "页面出血", "裁切线"]
sources:
  - title: "Inkscape · 入门指南 · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 源码 · toolbar-page.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/toolbar-page.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 页边距与出血

分别设置裁切线内的对齐范围与线外的出血区域。

1. 用**页面工具**选中页面，单击工具栏**页边距**框中的图标，展开各边距与**页面出血**控件。页面矩形表示裁切后的成品尺寸。

2. 输入统一边距，或展开各边字段分别设置上、右、下、左边距。在吸附控件中启用页边距吸附，将对象定位到边距参考线。

![页边距与出血 · 内边距 · 裁切线 · 出血区](./assets/controls.svg)

3. 向外设置出血，把靠边图形延展到出血区。出血设置本身不会补齐缺少的图像。

4. 四边出血均为 b 时，外框尺寸为 **(W + 2b) × (H + 2b)**。另加导出边距前，先比较导出范围与此外框。
