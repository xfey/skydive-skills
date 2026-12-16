---
name: rhino-curvature-draft
title: "曲率范围与拔模角度阈值"
description: "读取主曲率，并按指定脱模方向判断拔模角正负。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["CurvatureAnalysis", "DraftAngleAnalysis", "高斯", "平均", "半径"]
sources:
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curvature.htm"
  - title: "McNeel · Rhino 8 · DraftAngleAnalysis"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/draftangleanalysis.htm"
---

# 曲率范围与拔模角度阈值

**分析 → 曲面**中的假色由测量类型与数值范围共同决定。

- 用**曲率分析** `_CurvatureAnalysis`。主曲率为 k₁、k₂ 时，**高斯**为 k₁k₂。正值表示同向弯曲，负值表示鞍形，零表示至少一个主方向曲率为零。

- **平均**为 (k₁ + k₂)/2。**最小半径**对应较急的弯曲，**最大半径**对应较平缓方向。先用**自动范围**，比较多个面时固定上下限。

![曲率范围与拔模角度阈值 · K > 0 / K < 0 / 拔模角](./assets/controls.svg)

- **拔模角度分析** `_DraftAngleAnalysis` 可用世界 Z 轴、工作平面 Z 轴、视图或两点**设置方向**。平行于脱模方向的壁面拔模角为零。

- 例如把上限值设为 +2°，下限值设为 −2°。超过上限为蓝色，低于下限为红色，零为绿色。可按阈值创建拔模曲线作为可编辑边界。
