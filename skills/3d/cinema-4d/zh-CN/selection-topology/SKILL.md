---
name: cinema-4d-selection-topology
title: "循环选择、环状选择与平滑着色断开边界"
description: "根据拓扑选取相接的边链、跨面的对边，或由平滑着色断边包围的区域。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["循环选择", "环状选择", "平滑着色断开"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Loop Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLLOOPSELECTION.html"
  - title: "Cinema 4D 2026 · Ring Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLRINGSELECTION.html"
  - title: "Cinema 4D 2026 · Phong Break Selection"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLPHONGSELECTION.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 循环选择、环状选择与平滑着色断开边界

根据拓扑选取相接的边链、跨面的对边，或由平滑着色断边包围的区域。

- 边模式依次按 **U~L** 调用循环选择。指针靠近目标边，预览沿顶点相连的边链。

- **U~B** 调用环状选择，沿连续四边面的对边推进，选中的边彼此可以没有公共顶点。

![循环选择 (U~L) · 环状选择 (U~B) · 平滑着色断开 (U~N)](./assets/controls.svg)

- 极点、三角面或开放边界可能中断路径。用 **⇧+单击** 追加另一段预览，跨过中断处。

- **U~N** 调用选择平滑着色断开。边模式取边界，面模式取围合区域。执行**⇧C → 存储选集**以供复用。
