---
name: blender-graph-editor-cycles
title: "曲线编辑器插值、控制柄与函数曲线循环"
description: "用贝塞尔控制柄消除过冲，通过函数曲线循环避免重复播放首尾帧。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["曲线编辑器", "函数曲线", "循环", "自动钳制", "动画"]
sources:
  - title: "Blender 4.5 · 编辑函数曲线"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/graph_editor/fcurves/editing.html"
  - title: "Blender 4.5 · 函数曲线修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/graph_editor/fcurves/modifiers.html"
---

# 曲线编辑器插值、控制柄与函数曲线循环

周期等于末键帧号减首键帧号。24 帧周期可在第 1、25 帧插帧，播放第 1–24 帧。

- 悬停数值属性按 **I** 插帧。闭合循环的首尾值和切线斜率应一致。第 **13** 帧可用中间键设定极值。

- 打开 **曲线编辑器**，选择通道，按 **Home** 显示全部关键帧，选中要编辑的点。按 **T → 贝塞尔**，再按 **V → 自动钳制**。

- **自动钳制** 抑制极值附近的过冲。**T → 线性** 使每段变化率恒定，转向处速度突变。

![插值曲线 · 线性 · 贝塞尔 · 自动钳制](./assets/setup-curve.svg)

- 激活曲线，打开`N → 修改器 → 添加修改器 → 循环`，前后均选重复运动，将循环放在修改器首位。

- 播放范围扩到 **1–72** 看三次升降，峰值应在 **13、37、61**。第 73 帧与起点相同，所以截止到 72。

- **带偏移重复** 每轮向前播放时累加末值与首值之差。首尾值不同即可得到持续位移。

![循环方式 · 重复运动 · 带偏移重复](./assets/result-repeat.svg)
