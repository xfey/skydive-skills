---
name: sketchup-component-axes
title: "组件坐标轴、粘附与开孔"
description: "指定插入点，让开孔轮廓与组件粘附平面重合。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["设置组件坐标轴", "粘附到", "切割开口", "更改坐标轴"]
sources:
  - title: "SketchUp · Creating a Basic Component"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-basic-component"
  - title: "SketchUp · Adjusting a Components Insertion Point"
    url: "https://help.sketchup.com/zh-cn/sketchup/adjusting-components-insertion-point"
  - title: "SketchUp · Component Axes"
    url: "https://help.sketchup.com/zh-cn/sketchup/component-axes"
---

# 组件坐标轴、粘附与开孔

打开**编辑 → 制作组件**（`G`），单击**设置组件坐标轴**。把原点放在将来插入时的抓取点，再依次指定红轴和绿轴方向。

- 局部红绿平面是粘附平面，蓝轴是法线。贴面组件的接触边应在该平面上，蓝轴正向朝承载面外侧。

- **粘附到**可选**任意、水平、垂直、倾斜**的面。自由放置选**无**。移动承载面时，粘附实例会随面移动。

![局部 Z  ·  面法线 · 切割开口  ·  单个面](./assets/controls.svg)

- 启用粘附后勾选**切割开口**。将闭合边线直接放在组件内局部 Z = 0 的平面上。进入承载面所在的编辑环境再插入组件。

- 开孔只作用于承载面。平行的背面还需另行切割。移动或删除粘附实例后，承载面原来的开口会恢复。

- 既有定义可右键**更改坐标轴**。修改后留意插入点与局部缩放方向，尤其是使用坐标属性的动态组件。
