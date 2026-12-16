---
name: cinema-4d-cloth-animation
title: "布料响应、混合动画与气球超压"
description: "在布料标签上平衡表面柔韧度、动画目标和封闭体积。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["布料", "表面", "混合动画", "气球"]
sources:
  - title: "Cinema 4D 2026 · Cloth tag · Surface"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_SETTINGS_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Mix Animation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_FOLLOW_ANIMATION_GROUP.html"
  - title: "Cinema 4D 2026 · Cloth tag · Balloon"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-CLOTH_PBD_BALLOON_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 布料响应、混合动画与气球超压

在布料标签上平衡表面柔韧度、动画目标和封闭体积。

- 为分段网格添加**模拟标签 → 布料**，接触面加碰撞体。表面页的弯曲度控制折叠，弹力控制边的伸长，厚度决定碰撞间隔。

- **目标长度**低于 100% 时静止边长收缩，固定边界时高于 100% 可产生余量。用顶点贴图局部控制。

![表面 (弯曲度) · 混合动画 (使用钉子) · 气球 (超压 ×2)](./assets/controls.svg)

- **混合动画**中用**使用钉子**直接约束位置，用**使用力场**弹性跟随。用贴图调影响或强度，让部分网格自由运动。

- 闭合网格可启用**气球**。超压 1 保持体积，2 以两倍体积为目标。提高扩张时间可逐渐充气，并要给表面留出伸展余量。
