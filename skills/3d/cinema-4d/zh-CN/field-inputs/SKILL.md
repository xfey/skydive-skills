---
name: cinema-4d-field-inputs
title: "随机域、着色器域、样条、对象与变量标签层"
description: "在同一域列表采样噪波、纹理、邻近几何或已有组件数据。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["域", "随机域", "样条", "变量标签"]
sources:
  - title: "Cinema 4D 2026 · Random Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FRANDOM-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Shader Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FSHADER-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLSPLINE.html"
  - title: "Cinema 4D 2026 · Point Object Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPOLYGONOBJECT.html"
  - title: "Cinema 4D 2026 · Variable Tag Field Layer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLWEIGHT.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 随机域、着色器域、样条、对象与变量标签层

在同一域列表采样噪波、纹理、邻近几何或已有组件数据。

- 在效果器的**域**菜单选随机域。固定种子可重复图案。选噪波并增大缩放，让邻近采样在更大范围内平滑关联。

- 位图或程序着色器用**着色器域**。设置采样坐标后可独立移动域。使用渐变可看清映射方向。

![随机域 (噪波缩放) · 样条 (距离) · 变量标签 (已存数值)](./assets/controls.svg)

- 拖入样条可按沿线位置或到曲线的距离取值。网格会生成点对象层。根据是否需要保留顶点间的空隙，选择点或表面采样。

- 拖入顶点贴图、选集或 MoGraph 权重图的**标签图标**可生成变量标签层。只拖对象行提供的是几何数据。修改原权重可更新所有引用列表。
