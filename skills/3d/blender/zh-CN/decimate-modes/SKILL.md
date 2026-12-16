---
name: blender-decimate-modes
title: "精简修改器的折叠比率、反细分与平面划界"
description: "按三角面预算简化网格、逆转规则细分，或选择性融并共面边界。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["精简", "折叠", "反细分", "平面"]
sources:
  - title: "Blender 4.5 · 精简修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/decimate.html"
---

# 精简修改器的折叠比率、反细分与平面划界

精简读取上方修改器的几何结果，三种模式各有不同的复杂度指标。

- 物体模式选 **修改器 → 添加修改器 → 精简**。保留修改器即可对照求值面数与可编辑底模。

- **折叠 → 比率** 按三角面计算。输入 8 万三角面，目标 2 万时先设 **0.25**。若保留四边面，显示面数可能不同。

- 开启 **三角化** 保留折叠生成的三角面。可用顶点组及反转开关限定简化范围。

![简化后的拓扑](./assets/controls.svg)

- **反细分** 适合规则细分网格，两次迭代约抵消一次细分。破坏规则的编辑可能留下斜向边界。

- **平面 → 角度限制** 融并法向夹角较小的相邻面。从 **1°** 起调，用 **划界** 保留材质、缝合边或 UV 边界。法向传递排在精简之后。
