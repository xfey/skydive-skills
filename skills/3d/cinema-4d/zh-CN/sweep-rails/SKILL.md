---
name: cinema-4d-sweep-rails
title: "扫描顺序、样条约束与导轨控制"
description: "沿路径生成截面，或让已有分段的网格随样条导向变形。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["扫描", "样条约束", "样条导轨"]
sources:
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Wrap · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_SPLINEWRAP-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Rail Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSPLINERAIL-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 扫描顺序、样条约束与导轨控制

沿路径生成截面，或让已有分段的网格随样条导向变形。

- 在对象管理器中，将截面、路径、可选导轨依次作为**扫描**的同级子对象。终点从 0% 增至 100% 可逐渐生成，提高起点值可收短尾部。

- 用导轨方向控制截面朝向，用导轨缩放使截面尺寸随导轨距离变化。只需控制朝向时关闭缩放。

![扫描 (子级 1 → 2 → 3) · 样条约束 (适合样条) · 样条导轨 (−Z → +Z)](./assets/controls.svg)

- 已有网格可 **⇧+单击**样条约束，链接路径并将轴向设为网格纵向。**适合样条**会拉伸到指定区间，**保持长度**可配合偏移动画。

- 独立的**样条导轨**变形器接受一、二或四条边界。Z 向导轨应在参考空间中都从 −Z 指向 +Z，起点颠倒会造成交叉。
