---
name: autocad-units-insertion
title: "图形单位与插入比例"
description: "区分数值精度、角度约定与自动单位换算。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["插入比例", "UNITS", "UN", "INSUNITS", "INSUNITSDEFSOURCE", "INSUNITSDEFTARGET", "SCALE"]
sources:
  - title: "AutoCAD · UNITS（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1DAE2080-84E4-413E-BB4E-F5D2A96CB14A.htm"
  - title: "AutoCAD · INSUNITS（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8.htm"
  - title: "AutoCAD · 关于块单位和插入比例"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6C46049D-8636-442D-8BAC-CF4FD515FDC0.htm"
  - title: "AutoCAD for Mac · UNITS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1DAE2080-84E4-413E-BB4E-F5D2A96CB14A.htm"
---

# 图形单位与插入比例

`UNITS`（`UN`）打开**图形单位**（Mac **Format → Units**）。先明确一个模型单位代表的实际长度，再设置长度格式和插入单位。

- **长度 → 类型**控制读数。建筑和工程格式以英寸为基础，十进制可采用约定的任意统一单位。

- **精度**决定坐标显示的舍入位数，实际长度保持原值。标注样式另有显示精度。

![源图 / INSUNITS 6 · 目标图 / INSUNITS 4](./assets/controls.svg)

- **方向**设置零度方向，默认沿 X 正向朝东。勾选**顺时针**可反转正角度的方向。

- **插入比例**设置 `INSUNITS`（0 无单位、1 英寸、4 毫米、6 米）。米制源图插入毫米目标图时，先乘 1000，再应用手动比例。

- 无单位时查看 `INSUNITSDEFSOURCE` 和 `INSUNITSDEFTARGET`。注释性块忽略 `INSUNITS`。要改变现有几何对象大小可用 `SCALE`。
