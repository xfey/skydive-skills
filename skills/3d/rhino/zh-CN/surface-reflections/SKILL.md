---
name: rhino-surface-reflections
title: "曲面方向、斑马纹与环境贴图"
description: "检查 UV 朝向，从反射条纹判读位置、正切与曲率变化。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Dir", "Zebra", "EMap", "G0 位置", "G1 正切", "G2 曲率"]
sources:
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/dir.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zebra.htm"
  - title: "McNeel · Rhino 8 · EMap"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/emap.htm"
---

# 曲面方向、斑马纹与环境贴图

**分析 → 方向** `_Dir` 显示 U、V 和法线箭头。曲面法线遵循 U × V 的顺序。

- 开放面偏移前用**反转**检查方向。**反转U、反转V、对调UV**改变参数方向。封闭实体保持外向法线。

- 在相邻面上用**分析 → 曲面 → 斑马纹** `_Zebra`。旋转视图并切换**条纹方向**，使条纹跨过接缝。

![曲面方向、斑马纹与环境贴图 · G0 位置 / G1 正切 / G2 曲率](./assets/controls.svg)

- 条纹错开表示切向可能不连续，相接但有折角通常只达到 G1，平顺延续符合 G2 特征。先用**调整网格**排除网格过粗造成的锯齿。

- **环境贴图** `_EMap` 用指定图像观察大范围高光。隐藏边缘和结构线可连续观察反射。此图像用于分析显示。
