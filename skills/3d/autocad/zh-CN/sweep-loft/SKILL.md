---
name: autocad-sweep-loft
title: "扫掠路径与放样导向"
description: "沿曲线移动轮廓，或在有序横截面之间插值。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["导向", "SWEEP", "LOFT"]
sources:
  - title: "AutoCAD · SWEEP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2391CE97-3794-402C-8BC1-E2DCB452DD13.htm"
  - title: "AutoCAD · LOFT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0A041818-2E32-4212-A3D8-CE0361C3D229.htm"
  - title: "AutoCAD for Mac · SWEEP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2391CE97-3794-402C-8BC1-E2DCB452DD13.htm"
  - title: "AutoCAD for Mac · LOFT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0A041818-2E32-4212-A3D8-CE0361C3D229.htm"
---

# 扫掠路径与放样导向

`SWEEP`（Mac **Draw → 3D Modeling → Sweep**）先选轮廓，按 **Enter** 再选路径。实体模式下闭合轮廓生成实体，开放轮廓生成曲面。

- **对齐**使轮廓垂直于起点切线。**基点**指定轮廓上沿路径移动的点。

- **比例**设置末端因子。**扭曲**指定沿整条路径的旋转总量。急弯处的大截面可能自交。

![扫掠 / 单轮廓 · 放样 / 多截面 · 放样 / 导向](./assets/controls.svg)

- `LOFT` 按通过顺序选择至少两个横截面。从对应侧依次拾取可减少扭转。**仅横截面**直接插值。

- **导向**曲线必须与各横截面相交，始于首截面并止于末截面。**路径**使用一条与所有截面平面相交的曲线。
