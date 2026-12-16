---
name: autocad-extrude-presspull
title: "拉伸轮廓与按住并拖动的目标"
description: "由选择对象判断生成曲面、实体还是偏移面。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["倾斜角", "EXTRUDE", "EXT", "PRESSPULL", "DELOBJ"]
sources:
  - title: "AutoCAD · EXTRUDE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-85FD1106-8F10-4EE8-B0FB-99F1E3AEE405.htm"
  - title: "AutoCAD · PRESSPULL（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9D072BB2-D97F-41DB-8414-41BC83A16EFA.htm"
  - title: "AutoCAD · DELOBJ（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CB64587F-611E-441E-AB07-14B415BF535F.htm"
  - title: "AutoCAD for Mac · EXTRUDE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-85FD1106-8F10-4EE8-B0FB-99F1E3AEE405.htm"
  - title: "AutoCAD for Mac · PRESSPULL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9D072BB2-D97F-41DB-8414-41BC83A16EFA.htm"
---

# 拉伸轮廓与按住并拖动的目标

`EXTRUDE`（`EXT`，Mac **Draw → 3D Modeling → Extrude**）选择轮廓。**模式 → 实体**将闭合平面环拉伸为实体。开放轮廓生成曲面。

- 沿轮廓法向输入带正负号的高度，或用**方向**指定两点。**倾斜角**为正时收窄，为负时放宽。

- `DELOBJ=0` 保留源几何以供复用。向内倾斜过大可能在到达指定高度前就使截面收拢。

![开放 / 曲面 · 闭合 / 实体 · 环间区域](./assets/controls.svg)

- `PRESSPULL` 可拾取多条独立边围成的区域。在嵌套环之间拾取仅拉伸环带，再移动光标或输入高度。

- 单击实体面可拉伸该面。**Ctrl+单击**将面偏移并调整相邻面。用**多个**或 **Shift+单击** 选择多个目标。
