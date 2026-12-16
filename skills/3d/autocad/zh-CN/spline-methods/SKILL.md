---
name: autocad-spline-methods
title: "样条曲线拟合点与控制点"
description: "选择插值或控制多边形，调整相切方向与次数。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["控制点", "SPLINE", "SPL", "SPE", "SPLINEDIT"]
sources:
  - title: "AutoCAD · SPLINE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5E7D51E2-1595-4E0C-85F8-2D7CBD166A08.htm"
  - title: "AutoCAD · SPLINEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5530922C-6828-48B1-804C-EDD9053535BD.htm"
  - title: "AutoCAD for Mac · SPLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1CE964C7-057D-40CF-A112-38CB7283A666.htm"
---

# 样条曲线拟合点与控制点

`SPLINE`（`SPL`）→ **方式**可选**拟合**或 **CV**（Mac **Draw → Spline**）。两者都创建 NURBS 曲线。

- **拟合**生成三次样条曲线。公差为 0 时穿过指定点，正公差允许曲线偏离拟合点。

- 用**起点相切**和**端点相切**指定两端方向。**节点**控制点间距不均对形状的影响。

![拟合 / 公差 0 · 控制点 / 三次](./assets/controls.svg)

- **CV** 建立控制多边形。内部控制点牵引曲线，开放夹持曲线的首末多边形边决定端部切向。

- 放置控制点前选**阶数**。三次曲线至少需要四个控制点。次数越高，移动一点影响的区间越多。

- `SPLINEDIT`（`SPE`） → **拟合数据**修改拟合点或公差。**编辑顶点**操作控制框架，可能丢弃拟合数据。
