---
name: autocad-revolve-axis
title: "旋转轴与旋转角度"
description: "围绕有向轴旋转轮廓，生成部分或完整回转体。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["旋转轴", "REVOLVE", "REV", "DELOBJ"]
sources:
  - title: "AutoCAD · REVOLVE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6FF936FD-99BA-432A-A43B-4573FD924AF3.htm"
  - title: "AutoCAD · DELOBJ（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CB64587F-611E-441E-AB07-14B415BF535F.htm"
  - title: "AutoCAD for Mac · REVOLVE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-6FF936FD-99BA-432A-A43B-4573FD924AF3.htm"
---

# 旋转轴与旋转角度

`REVOLVE`（`REV`，Mac **Draw → 3D Modeling → Revolve**）→ 选轮廓 → **Enter**。需要单一轮廓时先合并相连线段。

- **模式**决定闭合轮廓生成实体还是曲面。开放曲线生成曲面。实体轮廓应位于轴的一侧以避免自交。

- 指定轴起点和端点，用**对象**选现有直线轴，或用当前 UCS 的 X、Y、Z 轴。点序决定轴正向。

![轮廓与轴 · 90° / 四分之一 · 360° / 整周](./assets/controls.svg)

- 输入 360 完整回转，输入 90 旋转四分之一圈。正旋转遵循有向轴的右手定则。

- **反向**或负角度改变旋转方向。部分回转时两种结果位于初始轮廓的不同侧。
