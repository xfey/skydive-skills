---
name: autocad-associative-arrays
title: "矩形、环形与路径阵列"
description: "控制间距、总跨度与朝向，保留可编辑阵列。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["关联阵列", "ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH", "ARRAYASSOCIATIVITY"]
sources:
  - title: "AutoCAD · ARRAYRECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BB3DA888-0C3A-4C68-A3ED-E0E528781205.htm"
  - title: "AutoCAD · ARRAYPOLAR（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A6E74297-2CB3-4B1C-A07B-69CD08630052.htm"
  - title: "AutoCAD · ARRAYPATH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D36C46CD-4E17-4A16-A387-C0B158EA5A9E.htm"
  - title: "AutoCAD · ARRAYASSOCIATIVITY（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-298A0544-E6C3-496F-9FA1-12AEC2FF5647.htm"
  - title: "AutoCAD for Mac · ARRAYPATH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-375092A8-A866-4B00-9BC6-3858F85EC366.htm"
---

# 矩形、环形与路径阵列

从**常用 → 修改 → 阵列**进入（Mac **Modify → Array**）。启用**关联**或设 `ARRAYASSOCIATIVITY=1`，保留整体可编辑的阵列。

- `ARRAYRECT` 沿三轴设置列、行和层。间距按对应点测量，4 列间距 20 的总跨度为 60。

- `ARRAYPOLAR` 指定中心点和填充角度。整圆用 360° 除以项目数，非整圆用扫角除以项目数减一所得的值。

![矩形 / 间距 · 环形 / 6 × 60° · 路径 / 相切](./assets/controls.svg)

- **旋转项目**让各项绕中心转向。关闭可使各项平行。项目数包括原始位置。

- `ARRAYPATH` 先选对象，再选曲线。**定数等分**均布指定数量，**定距等分**设定固定间距，可铺满整条路径。

- **对齐项目**使各项随路径切线转向。调整基点可控制每项与路径重合的位置。
