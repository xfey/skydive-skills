---
name: rhino-texture-mapping
title: "贴图轴通道、投影控件与 UV 岛"
description: "通过投影体放置贴图，或在 UV 空间编辑接缝与贴图岛。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ApplyPlanarMapping", "ApplyBoxMapping", "ApplyCylindricalMapping", "Unwrap", "UVEditor", "贴图轴", "贴图轴通道"]
sources:
  - title: "McNeel · Rhino 8 · 贴图轴"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/properties/texturemapping.htm"
  - title: "McNeel · Rhino 8 · Materials"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/materials.htm"
---

# 贴图轴通道、投影控件与 UV 岛

选取物件，打开**属性 → 贴图轴**。贴图轴通道编号要与材质中贴图使用的通道一致。

- **平面贴图轴** `_ApplyPlanarMapping` 使用矩形，**立方体贴图轴** `_ApplyBoxMapping` 按盒面投射，**圆柱体贴图轴** `_ApplyCylindricalMapping` 绕轴包覆。端面可按需加盖。

- 显示贴图轴控件以调整位置、旋转与大小。**UVW 拼贴**取 U=2、V=1 时沿 U 重复两次，用 **UVW 偏移**移动图案。

![贴图轴通道、投影控件与 UV 岛 · 平面 / 立方体 / 圆柱体](./assets/controls.svg)

- 要自定接缝，用**拆解 UV** `_Unwrap` 选择渲染网格分开的边，以共形、基于角度或尽可能保持刚性的方式展开。

- **UV 编辑器** `_UVEditor` 修改指定通道的贴图网格。移动或旋转 UV 岛，重新展开前添加顶点固定约束，再**打包贴图网格**以提高空间利用率。
