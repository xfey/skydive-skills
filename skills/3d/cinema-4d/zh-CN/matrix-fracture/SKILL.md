---
name: cinema-4d-matrix-fracture
title: "矩阵布点、分裂与泰森分裂来源"
description: "区分生成位置、控制已有部件和切出新碎片三种用途。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["矩阵", "分裂", "泰森分裂"]
sources:
  - title: "Cinema 4D 2026 · Matrix Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_MATRIX-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Fracture Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_FRACTURE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Voronoi Fracture · Sources"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_FRACTUREVORONOI-ID_SOURCES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 矩阵布点、分裂与泰森分裂来源

区分生成位置、控制已有部件和切出新碎片三种用途。

- 用**运动图形 → 矩阵 → 生成 → 仅矩阵**创建变换数据，暂不生成可渲染副本。直接对矩阵加效果器，多个对象模式克隆可共享它。

- 把已有对象放在**分裂**下。**直接**把每个直接子级视为一个克隆，**分裂片段**将不相连的网格块拆开控制。

![矩阵 (变换数据) · 分裂 (已有部件) · 泰森分裂 (种子点)](./assets/controls.svg)

- 切割实体时将其放入**泰森分裂**。在**来源**修改点生成器数量和种子，或拖入矩阵。每个种子形成最近点区域，再按网格裁切。

- 替换来源时关闭默认点源。局部加密种子可得到更小碎片。给分裂对象加简易效果器，可移动碎片而不改变切口分布。
