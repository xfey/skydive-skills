---
name: autocad-corner-treatments
title: "圆角半径与倒角距离"
description: "用尖角、相切圆弧或斜边连接转角。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["半径", "FILLET", "F", "CHA", "CHAMFER"]
sources:
  - title: "AutoCAD · FILLET（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-64F8B700-23B3-4BD6-8C03-66121AA13E8F.htm"
  - title: "AutoCAD · CHAMFER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B1DCF991-90A7-4DB0-96FC-BDA3FB76337C.htm"
  - title: "AutoCAD for Mac · FILLET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C5530CBC-0402-439E-842D-AF5795B903C2.htm"
  - title: "AutoCAD for Mac · CHAMFER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-46A24BD8-85EA-4F48-BFD0-9E9E0A336094.htm"
---

# 圆角半径与倒角距离

`FILLET`（`F`）→ **半径**设置相切圆弧，`CHAMFER`（`CHA`）生成直斜边。Mac 位于 **Modify**，Windows 位于**常用 → 修改**。

- 在两条线要保留的一侧分别拾取。**修剪**使原线接到新边，**不修剪**保留原长度。

- 开启修剪后，半径 0 将非平行线延伸或修剪成尖角。拾取第二条线时按 **Shift** 可临时生成尖角。

![尖角 / R = 0 · 相切 / R > 0 · 倒角 / D1、D2](./assets/controls.svg)

- 倒角的**距离**按选择顺序分配两段退距。**角度**使用第一条线上的距离和相对该线的角度。

- **多段线**处理一条二维多段线的适用转角。过短的段可能容不下指定半径或距离。

- **多个**可连续处理多对对象。每对之间可重新指定半径或距离。
