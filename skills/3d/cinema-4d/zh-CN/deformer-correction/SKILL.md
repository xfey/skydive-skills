---
name: cinema-4d-deformer-correction
title: "置换、表面绑定与点位修正"
description: "可用纹理、目标表面、碰撞体或手动点偏移驱动变形。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["置换", "表面", "修正"]
sources:
  - title: "Cinema 4D 2026 · Displacer Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_DISPLACER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Surface Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCASURFACEDEFORMER.html"
  - title: "Cinema 4D 2026 · Collision Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCACOLLISIONDEFORMER.html"
  - title: "Cinema 4D 2026 · Correction Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCACORRECTIONDEFORMER.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 置换、表面绑定与点位修正

可用纹理、目标表面、碰撞体或手动点偏移驱动变形。

- 选择细分网格，**⇧+单击**置换。在着色页加载着色器。中心强度模式下 50% 灰不移动，明暗值沿相反方向推移。

- 使用**表面**时链接带 UV 的目标，在静止姿态初始化绑定。附着几何会跟随目标变形，UV 接缝可能分断映射。

![置换 (着色器 → 高度) · 表面 (UV 绑定) · 修正 (排在变形器末尾)](./assets/controls.svg)

- 在**碰撞 → 碰撞体**列表加入接触对象。为接触过程设置动画，从首次相交前播放以计算随时间恢复的形状。

- 把**修正变形器**放在其他变形器下方。选中修正本身，进入点模式编辑计算后的参数对象。原参数仍可调整，但改变分段数可能破坏点的对应关系。
