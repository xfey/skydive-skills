---
name: rhino-tracking-constraints
title: "智慧轨迹、正交与垂直模式"
description: "结合临时轨迹线、角度限制和独立高度指定空间点。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SmartTrack", "Ortho", "OrthoAngle", "智慧轨迹", "正交", "垂直模式"]
sources:
  - title: "McNeel · Rhino 8 · 智慧轨迹"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/options/modeling_aids_smarttrack.htm"
  - title: "McNeel · Rhino 8 · Ortho"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/ortho.htm"
  - title: "McNeel · Rhino 8 · 精确建模"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/user_interface/accurate_modeling.htm"
---

# 智慧轨迹、正交与垂直模式

在状态栏启用**智慧轨迹** `_SmartTrack` 并打开物件锁点。取得智慧点后仍可继续指定位置。

- 在端点、点、中点、中心点或顶点悬停取得智慧点。轻敲 ⌘（Windows 用 Ctrl）手动放置，连敲两次清空。再取得一点，沿两条轨迹线找到交点。在**建模辅助 → 智慧轨迹与参考线**调整延迟时间和智慧点的最大数目。

- **正交** `_Ortho` 按**正交角度** `_OrthoAngle` 的增量限制方向。按住 Shift 可暂时反转正交状态，指向所需方向时按 Tab 可锁定方向。

![智慧轨迹、正交与垂直模式 · 智慧轨迹 / 正交 / 垂直模式](./assets/controls.svg)

- 指定点时用 **⌘+单击**（Windows 用 **Ctrl+单击**）设垂直模式基点。松开按键，沿工作平面法线点选或输入高度。

- 输入 `r8,2,0` 表示相对上一点的位移，`8,2,0` 表示工作平面坐标，`w8,2,0` 使用世界坐标。
