---
name: cinema-4d-liquid-mesh
title: "液体发射与网格重建"
description: "2025.3 起可选择初始填充或连续流动，并在粒子分辨率之外独立重建表面。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2025.3–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["液体填充", "液体网格", "表面"]
sources:
  - title: "Cinema 4D 2026 · Introduction to Liquid Simulation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Liquid_Particles_Introduction.html"
  - title: "Cinema 4D 2026 · Liquid Fill Emitter · Emission"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPLIQUIDFILLEMITTER-FP_LIQUIDFILLEMITTER_MESH.html"
  - title: "Cinema 4D 2026 · Liquid Mesh · Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLIQUIDMESH-LIQUID_MESH_PROPERTY.html"
  - title: "Cinema 4D 2026 · Liquid Mesh · Export"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLIQUIDMESH-LIQUID_MESH_EXPORT_PANEL.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 液体发射与网格重建

2025.3 起可选择初始填充或连续流动，并在粒子分辨率之外独立重建表面。

- 用 **⇧C → 液体填充发射器**，通过闭合源建立初始体积。指定填充方向与填充百分比。持续注入时改用**液体流发射器**。

- 生成网格前先在模拟设置调整粒子间距。填满的三维区域内，间距减半可能产生约八倍的粒子。

![液体填充 (粒子间距) → 液体网格 (体素大小) → 表面 (平滑迭代)](./assets/controls.svg)

- 在同一模拟场景添加**液体网格**。用粒子群组的包括或排除限定液体。减小体素大小提高表面分辨率，影响缩放控制邻近粒子的融合。

- 小液滴消失时降低平滑强度。在导出页保留颜色供粒子着色，保留速率供运动模糊。细化网格无法补回缺失的粒子运动。
