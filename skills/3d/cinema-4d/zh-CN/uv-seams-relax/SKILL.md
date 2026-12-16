---
name: cinema-4d-uv-seams-relax
title: "UV 接缝、拆解与约束松弛"
description: "在模型上指定切口，展开 UV 区块，再通过固定边界控制松弛。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["标记为接缝", "UV 拆解", "松弛 UV"]
sources:
  - title: "Cinema 4D 2026 · Mark as seam"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Tools_Mark_As_Seam.html"
  - title: "Cinema 4D 2026 · UV Unwrap and Relax"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVUNWRAP.html"
  - title: "Cinema 4D 2026 · UV Unwrap and Relax · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVUNWRAP-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · UV Tools and Commands"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Tools_in_Mesh_Menu.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# UV 接缝、拆解与约束松弛

在模型上指定切口，展开 UV 区块，再通过固定边界控制松弛。

- 在 **UV 编辑**布局沿切口选边。2026 用 **⇧C → 标记为接缝**，较早版本在松弛 UV 中用所选边切开。封闭曲面需留开口才能展开。

- 选目标面区。在 **UV 拆解和松弛**中用重置和拆解生成新布局。局部修正时保留现有 UV，只松弛所选区域。

![标记为接缝 (边选集) → UV 拆解 (分离区块) → 松弛 UV (ABF · LSCM)](./assets/controls.svg)

- **LSCM** 快速保角展开，**ABF** 优化角度，曲面区块失真可能更小，计算较慢。比较时保持区块比例一致，观察棋盘格长宽比。

- 用**固定边界**锁定轮廓，或用**固定相邻边**保留与邻近 UV 的接合。需要维持现有排布时，松弛阶段关闭打包区块。
