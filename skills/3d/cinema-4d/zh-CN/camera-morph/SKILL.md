---
name: cinema-4d-camera-morph
title: "摄像机层级与摄像机变换混合"
description: "由独立摄像机在多个视角间插值，源摄像机仍可编辑。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["层级控制", "摄像机变换", "输出摄像机"]
sources:
  - title: "Cinema 4D 2026 · Camera Morph"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMORPHCAM.html"
  - title: "Cinema 4D 2026 · Camera Morph · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMORPHCAM-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Target Expression"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTARGETEXPRESSION.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 摄像机层级与摄像机变换混合

由独立摄像机在多个视角间插值，源摄像机仍可编辑。

- 把摄像机放在轨道中心的空对象下，沿局部 Z 偏移摄像机，旋转空对象实现环绕。摄像机上的目标标签可跟随独立兴趣点。

- 选源摄像机，执行 **⇧C → 变换摄像机**。视窗与渲染均启用新摄像机，其摄像机变换标签引用原摄像机。

![层级控制 (轨道与距离) → 摄像机变换 (混合 0% → 100%) → 输出摄像机 (活动视图)](./assets/controls.svg)

- **简易变换**中设摄像机 1、2，把混合从 0% 动画到 100%。**多重变换**可调整列表顺序改变经过各机位的路线。

- 用线性或柔和插值控制路径，用混合曲线调整节奏。在**变换轨迹**决定焦距跟随源摄像机还是保持固定。
