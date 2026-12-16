---
name: sketchup-drawing-axes
title: "重设绘图坐标轴与复位"
description: "让矩形与推导方向对齐斜面，同时保持模型几何位置。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["坐标轴", "对齐坐标轴", "重置", "绘图平面"]
sources:
  - title: "SketchUp · Adjusting the Drawing Axes"
    url: "https://help.sketchup.com/zh-cn/sketchup/adjusting-drawing-axes"
  - title: "SketchUp · 绘图基础和概念简介"
    url: "https://help.sketchup.com/zh-cn/sketchup/introducing-drawing-basics-and-concepts"
---

# 重设绘图坐标轴与复位

**工具 → 坐标轴**重新定位绘图坐标系。打开**视图 → 坐标轴**，实线为正方向，虚线为负方向。

- 依次单击新原点、红轴正向上的一点、红绿平面内绿轴一侧的一点。蓝轴方向由前两轴决定。

- 确定第一方向前，点按 **⌘**（Windows **Alt**）轮换活动轴。双击可保留方向，仅移动原点。

![原点 → 红轴 → 绿轴 · 重置  ·  默认坐标轴](./assets/controls.svg)

- 右键单击面 → **对齐坐标轴**，快速建立工作坐标系。在该平面起画矩形，沿红绿轴推导贴合边线。

- 右键坐标轴 → **移动**可输入平移和旋转数值。坐标系改变，既有边线留在原处。场景勾选**坐标轴位置**可保存该状态。

- 右键可见坐标轴 → **重置**恢复默认坐标系。**隐藏**仅关闭显示。组件的**更改坐标轴**单独修改组件插入基准。
