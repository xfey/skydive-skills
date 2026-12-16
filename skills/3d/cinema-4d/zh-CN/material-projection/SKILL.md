---
name: cinema-4d-material-projection
title: "材质投射、UVW 转换与固定材质"
description: "选择投射方式、生成坐标，或记录参考姿态让纹理随形变贴合。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["固定材质标签", "UVW", "平直", "柱状", "固定材质"]
sources:
  - title: "Cinema 4D 2026 · Material Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTEXTURE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pin Material Tag"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TSTICKTEXTURE.html"
  - title: "Cinema 4D 2026 · Pin Material Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TSTICKTEXTURE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · UVW From Projection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/55318.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 材质投射、UVW 转换与固定材质

选择投射方式、生成坐标，或记录参考姿态让纹理随形变贴合。

- 打开**材质标签 → 投射**。平直沿单轴投射，立方体从六向投射，柱状适合侧壁但端面拉伸，收缩包裹把接缝收拢到一极。

- 纹理模式用 **E、R、T** 调整投射框。偏移 U/V 移动图像，平铺 U 翻倍使单次重复宽度减半。可用独立选集标签限定端面。

![平直 (单一平面) · 柱状 (侧壁) · 固定材质 (参考姿态)](./assets/controls.svg)

- 选投射标签后执行 **⇧C → 生成 UVW 坐标**。改用 UVW 贴图，在 UV 编辑中处理生成的 UVW 标签。

- 变形网格在中性姿态添加**固定材质**（旧称 Stick Texture）。记录可更新多边形对象参考，新增点可能破坏已有对应关系。
