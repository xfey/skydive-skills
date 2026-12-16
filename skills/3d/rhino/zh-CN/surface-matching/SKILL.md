---
name: rhino-surface-matching
title: "曲面匹配的边缘对应与 G2 连续性"
description: "调整未修剪边缘的衔接方式，维持另一端并控制结构线走向。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["MatchSrf", "Zebra", "CurvatureGraph", "G2", "连续性", "结构线"]
sources:
  - title: "McNeel · Rhino 8 · MatchSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/matchsrf.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zebra.htm"
  - title: "McNeel · Rhino 8 · Curvature"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curvature.htm"
---

# 曲面匹配的边缘对应与 G2 连续性

用**曲面 → 曲面编辑工具 → 匹配** `_MatchSrf`。先选要修改的未修剪边，再在同侧端点附近选目标边。目标可已修剪。

- **连续性**可设位置、正切或曲率。G2 会调整横跨接缝的弯曲程度。用**维持另一端**限制对边的变化。

- 若目标也未修剪，**互相衔接**会同时修改两面。关闭可保持目标不变。

![曲面匹配的边缘对应与 G2 连续性 · 端到端 / 最接近点](./assets/controls.svg)

- 在较长目标边上勾选**以最接近点衔接边缘**做局部对应，关闭时端到端伸缩。**维持结构线方向**保留原走向，**与目标边缘垂直**使结构线在切平面内正交于目标边。

- **精确衔接**可增加结构以满足距离、正切和曲率限制。用**斑马纹** `_Zebra` 观察反射，用**曲率图形** `_CurvatureGraph` 对比跨缝曲率。
