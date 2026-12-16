---
name: rhino-curve-continuity
title: "匹配曲线端点与判读曲率图形"
description: "设置 G0、G1 或 G2 连续性，以相同缩放比观察接点。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Match", "CurvatureGraph", "G0 · 位置", "G1 · 正切", "G2 · 曲率"]
sources:
  - title: "McNeel · Rhino 8 · Match"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/match.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curvature.htm"
---

# 匹配曲线端点与判读曲率图形

**曲线 → 曲线编辑工具 → 匹配** `_Match` 通过调整开放曲线的端部来衔接目标。

- 先选要修改的端点，再选目标端。勾选**相互衔接**则同时调整两条曲线。

- **位置** G0 使端点重合，**正切** G1 还要求切向一致，**曲率** G2 进一步匹配接点的弯曲程度。

![匹配曲线端点与判读曲率图形 · G0 · 位置 / G1 · 正切 / G2 · 曲率](./assets/controls.svg)

- 用**维持另一端**保护远端的位置、正切或曲率。**组合**生成多重曲线，选曲率衔接时可用**合并**形成单一曲线。

- 用**分析 → 曲线 → 打开曲率图形** `_CurvatureGraph`。提高密度增加采样，增大缩放比拉长梳齿。正切接点处齿高突变表示曲率不同，换侧表示反曲。
