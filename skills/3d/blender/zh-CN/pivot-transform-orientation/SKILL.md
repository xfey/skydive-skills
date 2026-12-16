---
name: blender-pivot-transform-orientation
title: "变换轴心点与自定义坐标系"
description: "分别指定旋转中心与轴向，将面法向保存为可复用的变换坐标系。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["变换轴心点", "变换坐标系", "3D 游标", "局部"]
sources:
  - title: "Blender 4.5 · 变换方向"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/orientation.html"
  - title: "Blender 4.5 · 变换轴心点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/pivot_point/index.html"
  - title: "Blender 4.5 · 各自的原点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/pivot_point/individual_origins.html"
---

# 变换轴心点与自定义坐标系

轴心点决定旋转与缩放中心，坐标系决定轴向约束和操纵器朝向。

- 3D 视图按主键盘 **句号** 打开 **变换轴心点**，按 **逗号** 打开 **变换坐标系**，两者也都在顶栏。

- **质心点** 取选中位置的平均值，**活动元素** 以活动项为中心，**各自的原点** 让不同物体或断开的面区域分别绕自身中心旋转。

- 需要外部中心时先选参照，按 **Shift+S → 游标 -> 选中项**，改选待变换元素，把轴心点设为 **3D 游标** 再旋转。

![旋转中心](./assets/controls.svg)

- 在 **全局** 坐标系输入 **G X X 2**，沿局部 X 移动两单位。其他坐标系下重复轴键则切换到全局 X。

- 编辑模式选一个面，点 **坐标系 → +** 或 **F3 → 创建坐标系**。选用该坐标系，改选其他元素后仍可按 **G Z** 沿保存的法向移动。
