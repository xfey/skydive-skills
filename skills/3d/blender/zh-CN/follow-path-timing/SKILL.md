---
name: blender-follow-path-timing
title: "跟随路径的时间、固定位置与轴向对齐"
description: "用曲线估算时刻或独立偏移系数控制进度，指定前进轴与向上轴。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["跟随路径", "偏移系数", "路径动画", "跟随曲线"]
sources:
  - title: "Blender 4.5 · 跟随路径约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/relationship/follow_path.html"
  - title: "Blender 4.5 · 路径动画"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/curves/properties/path_animation.html"
---

# 跟随路径的时间、固定位置与轴向对齐

多物体可共用一条曲线的时间，也可分别指定归一化位置。

- 选择移动物体，打开 **物体约束 → 添加物体约束 → 跟随路径**，**目标** 选曲线。按 **Option+G**（Windows **Alt+G**）清除多余位置偏移。

- 关闭 **固定位置**，点 **动画路径**，设置 **曲线数据 → 路径动画 → 帧**。**偏移** 按帧错开时间。修改 **估算时刻** 会影响共用曲线时间的所有物体。

- 独立控制时打开 **固定位置**。在不同帧将 **偏移系数** 设为 **0** 和 **1**，分别悬停按 **I**。曲线编辑器用 **T → 线性** 让系数匀速变化。

![开放样条线上的位置](./assets/controls.svg)

- 开启 **跟随曲线**，前进轴与向上轴要不同。摄像机用 **−Z** 向前、**Y** 向上。已有旋转导致偏转时按 **Option+R**（Windows **Alt+R**）清除。

- 异常侧倾时编辑路径，选控制点按 **Option+T**（Windows **Alt+T**）清空倾斜量，再按 **Ctrl+T** 调整局部倾斜。
