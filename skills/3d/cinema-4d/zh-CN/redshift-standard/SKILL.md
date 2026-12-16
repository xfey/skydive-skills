---
name: cinema-4d-redshift-standard
title: "Redshift 标准材质的分层与能量分配"
description: "构建物理材质时分别控制基础表面、透射体积和外层涂层。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["标准材质", "金属度", "透射", "Redshift", "反射", "涂层", "薄膜"]
sources:
  - title: "Redshift · Standard Material"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Standard_Material.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Redshift 标准材质的分层与能量分配

构建物理材质时分别控制基础表面、透射体积和外层涂层。

- 在 Redshift 项目执行 **⇧C → 标准材质**。打开节点编辑器，将标准材质接到 **Output → Surface**。基础颜色接彩色纹理，标量贴图按 Raw 数据读取。

- **Metalness（金属度）**取 0 表示电介质，取 1 表示由基础颜色染色反射的导体。反射粗糙度接近 0 时反射清晰，提高后高光变宽。

![反射 (粗糙度 0 → 1) · 涂层 (独立粗糙度) · 薄膜 (厚度单位 nm)](./assets/controls.svg)

- 用 **Transmission（透射）**控制穿过实体的折射光，按场景比例调深度以控制吸收。单层薄面用 Thin Walled。实体内部漫散射用 Subsurface 的权重与半径。

- **Coat（涂层）**添加独立反射界面，可单设折射率与粗糙度。**Thin Film（薄膜）**的干涉色随纳米厚度和视角变化。两者均可保留基础金属度。
