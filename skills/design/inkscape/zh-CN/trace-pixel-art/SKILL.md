---
name: inkscape-trace-pixel-art
title: "像素画白描与对角连接"
description: "在生成平滑或直线边界前确定对角像素的连接方式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["白描位图", "像素画", "泰森多边形", "B-splines"]
sources:
  - title: "Inkscape · 入门指南 · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 源码 · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 像素画白描与对角连接

在生成平滑或直线边界前确定对角像素的连接方式。

1. 选择小型像素图。打开**路径 → 白描位图**（**⇧⌥B**，**Shift+Alt+B**），选**像素画**判断相邻像素关系。

2. 提高**曲线**权重以优先连接连续长线。对角连接出现冲突时提高**孤立像素**权重可减少单个孤点。

![像素画白描与对角连接 · 对角像素 · 阶梯边缘 · 样条边缘](./assets/controls.svg)

3. 调整稀疏像素的窗口半径，改变参与判断的邻域范围。在预览中比较交接处。

4. 选**泰森多边形**生成直线段，选 **B-splines** 得到曲线轮廓。需要保留台阶轮廓时开启保留阶梯状失真。
