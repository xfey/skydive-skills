---
name: rhino-sweep-rails
title: "扫掠方向、双轨缩放与控制断面"
description: "按路径约束选择扫掠方式，控制断面转动和高度变化。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Sweep1", "Sweep2", "NetworkSrf", "单轨扫掠", "双轨扫掠", "网线"]
sources:
  - title: "McNeel · Rhino 8 · Sweep1"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/sweep1.htm"
  - title: "McNeel · Rhino 8 · Sweep2"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/sweep2.htm"
  - title: "McNeel · Rhino 8 · NetworkSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/networksrf.htm"
---

# 扫掠方向、双轨缩放与控制断面

路径沿长度方向延伸，按顺序选断面并统一端点或接缝方向。选路径时用**连锁边缘**连续选择相邻边。

- **曲面 → 单轨扫掠** `_Sweep1` 先选一路径再选断面。**自由扭转**旋转断面以维持它与路径的夹角。

- **走向**用轴向决定旋转。用**设置轴向**指定统一的向上参考。路径切向平行于该轴时朝向难以确定。

![扫掠方向、双轨缩放与控制断面 · 单轨扫掠 / 双轨扫掠 / 网线](./assets/controls.svg)

- **双轨扫掠** `_Sweep2` 先选两条路径再选断面。断面端点可锁定至两轨对应编辑点。宽度随轨距变化，打开**保持高度**可解除高度与宽度的联动缩放。

- 用**加入控制断面**在断面之间分别点选两轨的对应点，修正错位。完整双向曲线网可改用**网线** `_NetworkSrf`。
