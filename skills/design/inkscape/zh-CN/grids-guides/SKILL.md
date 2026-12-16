---
name: inkscape-grids-guides
title: "网格几何与精确参考线"
description: "建立重复坐标系统，或单独定位带角度的辅助线。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["参考线", "矩形网格", "菱形网格", "模块网格"]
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

# 网格几何与精确参考线

建立重复坐标系统，或单独定位带角度的辅助线。

1. 按 **⇧⌘D**（**Ctrl+Shift+D**）进入**文件 → 文档属性 → 网格**，添加矩形网格并设置原点与横纵间距。按 **#** 切换显示。

2. 需要两条斜轴时选菱形网格，需要带间隔的区块时选模块网格。另行开启网格吸附。

![网格几何与精确参考线 · 矩形网格 · 菱形网格 · 参考线角度](./assets/controls.svg)

3. 从标尺拖出参考线。双击参考线输入锚点坐标和角度。按住 **Shift** 拖动线条可绕锚点旋转。

4. 执行**对象 → 对象转化成参考线**（**Shift+G**）可将适用的几何对象替换为参考线。要保留源对象先创建副本。按竖线键切换参考线显示。
