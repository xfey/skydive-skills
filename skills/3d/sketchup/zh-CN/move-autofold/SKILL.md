---
name: sketchup-move-autofold
title: "移动基点、拉伸与自动折叠"
description: "通过两点精确平移，并控制顶点离开平面时产生的折线。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["移动", "自动折叠", "拉伸", "推导"]
sources:
  - title: "SketchUp · 移动实体"
    url: "https://help.sketchup.com/zh-cn/sketchup/moving-entities-around"
  - title: "SketchUp · Stretching Geometry"
    url: "https://help.sketchup.com/zh-cn/sketchup/stretching-geometry"
  - title: "SketchUp · 绘图基础和概念简介"
    url: "https://help.sketchup.com/zh-cn/sketchup/introducing-drawing-basics-and-concepts"
---

# 移动基点、拉伸与自动折叠

**工具 → 移动**（`M`）作用于预选对象。单击已知基点，再单击目标点。两点均可在选区外，用来套用已有位移。

- 未预选时悬停可取顶点、边、面或已关闭的对象。移动端点会拉伸所有相连边，移动群组则整体平移其内容。

- 按 **↑** 沿蓝轴移动，再悬停于目标高程的顶点。也可沿推导方向移动，输入 `250mm` 指定位移。

![基点 → 目标点 · 自动折叠  ·  新增折线](./assets/controls.svg)

- 在毫米模型中，输入 `[300,0,500]` 可把基点放到相对模型原点的指定坐标，输入 `<300,0,500>` 则从基点原位按该向量移动。

- SketchUp 会保持每个面共面。角点无法移出平面时，点按 **⌘**（Windows **Alt**）切换**自动折叠**再移动。新边把扭曲区域分成平面面片。

- 要指定折痕，移动前先画对角线。**视图 → 隐藏的几何图形**可显示柔化的折线。删除不共面面片之间的折线会连带删除面。

- 光标旁加号表示**复制**，由 **⌥**（Windows **Ctrl**）切换。要拉伸原几何体，切回普通移动。
