---
name: inkscape-canvas-views
title: "画布检查与分割显示"
description: "在同一文档和缩放级别下对比几何轮廓与渲染外观。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["缩放", "叠加轮廓", "分割显示", "X 射线"]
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

# 画布检查与分割显示

在同一文档和缩放级别下对比几何轮廓与渲染外观。

1. 画布获得焦点后，按 **3** 适合选中对象，**4** 适合绘图，**5** 适合当前页面。按反引号键返回上次缩放。

2. 按住鼠标中键拖动画布。开启空格平移后，按住**空格**移动鼠标也可平移。按住 **Q** 临时放大，松开返回原来的视野。

![画布检查与分割显示 · 渲染视图 · 叠加轮廓 · 分割显示](./assets/controls.svg)

3. 用**视图 → 显示模式 → 叠加轮廓**查看被遮挡的边。选**无滤镜**可略过耗时的渲染，并保留滤镜定义。

4. 按 **⌘6**（**Ctrl+6**）切换**视图 → 分割显示 → 分割**，拖动分界线对比两侧。用 **⌥6**（**Alt+6**）切换跟随指针的 X 射线视图。
