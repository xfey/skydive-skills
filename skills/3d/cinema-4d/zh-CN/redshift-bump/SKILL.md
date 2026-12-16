---
name: cinema-4d-redshift-bump
title: "凹凸高度、法线贴图与圆角节点"
description: "通过标量高度、RGB 向量或到锐边的距离改变着色法线。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "凹凸贴图", "法线贴图", "圆角"]
sources:
  - title: "Redshift · Bump Map"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bump+Map.html"
  - title: "Redshift · Normal Map"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Normal+Map.html"
  - title: "Redshift · Round Corners"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Round+Corners.html"
  - title: "Redshift · Bump Blender"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bump+Blender.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 凹凸高度、法线贴图与圆角节点

通过标量高度、RGB 向量或到锐边的距离改变着色法线。

- 在**节点编辑器 → 纹理**将数据贴图设为 Raw。灰度高度接 **Bump Map → Input**，选择 Height Field，输出接标准材质的凹凸贴图端口。

- RGB 法线纹理使用 **Normal Map** 或 Bump Map 的切线空间法线输入。Redshift 默认按 OpenGL 读取，DirectX 绿色通道需开启 Flip Normal Y。

![凹凸贴图 (高度 · Raw) · 法线贴图 (切线空间) · 圆角 (半径)](./assets/controls.svg)

- 按场景单位设 **Round Corners → Radius**。输出接凹凸输入，已有凹凸信号时通过 **Bump Blender** 合并。初始半径可小于网格最窄倒角。

- 高度缩放控制凹凸明暗。这些节点保留原轮廓。轮廓或投影也需起伏时用几何倒角或置换。
