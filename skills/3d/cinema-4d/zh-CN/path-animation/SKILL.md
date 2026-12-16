---
name: cinema-4d-path-animation
title: "对齐曲线、目标与振动标签"
description: "用层级分开控制路径位置、朝向与附加振动。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["对齐曲线", "目标", "振动"]
sources:
  - title: "Cinema 4D 2026 · Align to Spline Expression · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TALIGNTOSPLINE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Target Expression"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTARGETEXPRESSION.html"
  - title: "Cinema 4D 2026 · Vibrate Expression · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TVIBRATE-ID_TAGPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 对齐曲线、目标与振动标签

用层级分开控制路径位置、朝向与附加振动。

- 选空对象执行 **⇧C → 对齐曲线**。链接样条路径，将位置从 0% 动画到 100%。均匀中间点与线性关键帧有助于匀速运动。

- 启用相切并指定前进轴，让对象顺着曲线转向。轨道路径中的第二条样条控制侧倾。多段样条需指定分段。

![对齐曲线 (0% → 100%) → 目标 (上行矢量) → 振动 (相对)](./assets/controls.svg)

- 要独立瞄准，关闭相切，在子级添加**目标**标签。链接目标，将上行矢量对象放在视线之外以稳定侧倾。

- 再给下一级开启**振动 → 相对**，在局部轴叠加运动。振幅控制幅度，频率控制速率，种子改变随机图案。规则脉冲产生周期运动。
