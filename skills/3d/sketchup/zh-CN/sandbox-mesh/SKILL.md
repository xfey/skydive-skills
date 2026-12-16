---
name: sketchup-sandbox-mesh
title: "沙箱地形、曲面起伏与网格密度"
description: "从等高线生成三角网，塑造网格起伏并局部加密。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["沙箱", "等高线", "曲面起伏", "添加细节", "翻转边线"]
sources:
  - title: "SketchUp · 创建 3D 地形"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-terrain-scratch"
  - title: "SketchUp · 雕刻和微调地形"
    url: "https://help.sketchup.com/zh-cn/sketchup/sculpting-and-fine-tuning-terrain"
  - title: "SketchUp · Softening, Smoothing, and Hiding Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/softening-smoothing-and-hiding-geometry"
---

# 沙箱地形、曲面起伏与网格密度

**绘制 → 沙箱（沙盒）→ 基于等高线**按所选边的实际高程生成三角网。先从侧面查看，共面等高线只会得到平坦的不规则三角网（TIN）。

- **基于网格**（从零开始）生成矩形网格。间距字段激活时输入 `2m` 等数值，再定首角、长度和宽度。间距减半，三角面数约变为四倍。

- 进入生成的地形群组。选**工具 → 沙箱 → 曲面起伏**，输入半径，单击影响中心并上下移动。输入位移精确控制升降量。

![基于网格  ·  间距 · 曲面起伏  ·  影响半径](./assets/controls.svg)

- 半径越大，参与变形的顶点越多。半径小于网格间距时可能只影响一个点。预选面片可移动指定区域。

- **添加细节**在选中面片或边上插入顶点。设置高度，或按住 **Shift** 水平移动。局部加密后可再次使用曲面起伏。

- 打开**视图 → 隐藏的几何图形**，用**翻转边线**切换相邻三角面的对角线。可改变四点间的坡向而无需增加顶点。
