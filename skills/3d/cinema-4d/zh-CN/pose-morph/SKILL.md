---
name: cinema-4d-pose-morph
title: "姿态变形的通道、目标与混合"
description: "把点形状或变换存为可复用姿态，并独立动画各姿态强度。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["姿态变形", "基础姿态", "编辑", "动画"]
sources:
  - title: "Cinema 4D 2026 · Pose Morph"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAPOSEMORPH.html"
  - title: "Cinema 4D 2026 · Pose Morph · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAPOSEMORPH-ID_TAGPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 姿态变形的通道、目标与混合

把点形状或变换存为可复用姿态，并独立动画各姿态强度。

- 添加**角色标签 → 姿态变形**。在基础页为网格形变勾选点，为变换勾选位置、缩放和旋转。启用层级可纳入子对象通道。

- 在**编辑**模式保留基础姿态作为中性参考。点击**添加姿态**，选中新姿态并在满强度下编辑网格。修改基础姿态会改变所有目标的参考。

![基础姿态 (参考状态) → 编辑 (添加姿态) → 动画 (强度 0–100%)](./assets/controls.svg)

- 已有目标可将匹配的副本拖入姿态列表。点变形要保持点数与点序一致。相对混合叠加与基础姿态的差值，绝对模式使用目标数值。

- 切到**动画**模式分别给滑杆打帧。线性点变形在 50% 时走到目标一半。多个相对姿态叠加可能超出单个姿态的范围。
