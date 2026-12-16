---
name: cinema-4d-spline-generators
title: "挤压、旋转、放样与样条遮罩"
description: "根据曲面由方向、旋转轴还是一系列截面决定来选择生成器。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["样条遮罩", "挤压", "旋转", "放样"]
sources:
  - title: "Cinema 4D 2026 · Extrude Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEXTRUDE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Lathe object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLATHE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Loft · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLOFT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Mask · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_SPLINEMASK-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 挤压、旋转、放样与样条遮罩

根据曲面由方向、旋转轴还是一系列截面决定来选择生成器。

- 选闭合样条，**⌥+单击**（Windows **Alt+单击**）挤压。方向与偏移决定深度，细分数增加沿深度的分段，封顶和倒角控制两端。

- 在挤压下加入**样条遮罩**，外轮廓在前，切割轮廓在后。选 **A 减 B**，轴向匹配公共平面。交换输入可反转差集。

![挤压 (闭合轮廓) · 旋转 (角度 360°) · 放样 (U × V)](./assets/controls.svg)

- **旋转**让子级轮廓绕生成器局部 Y 轴旋转。移动轮廓决定半径，角度决定弧长范围，细分数决定环向分段。

- **放样**按管理器顺序连接子样条。统一起点和方向可避免扭转。U 控制截面上的细分，V 控制截面之间的细分。
