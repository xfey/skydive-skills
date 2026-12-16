---
name: autocad-dwg-compare
title: "DWG 比较、输入与快照"
description: "查看差异集，将选定改动引入主图并输出比较快照。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["DWG 比较", "COMPARE", "COMPAREIMPORT", "COMPAREEXPORT", "COMPARECLOSE"]
sources:
  - title: "AutoCAD · COMPARE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4B96F5FD-C9CF-4E2E-996E-E00914F8D99E.htm"
  - title: "AutoCAD · COMPAREIMPORT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A1EC80D4-173A-4D1B-8922-3B6A9E98FFE9.htm"
  - title: "AutoCAD · COMPAREEXPORT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-21DDB9BA-29E4-4781-BBC5-D5D800B371BA.htm"
  - title: "AutoCAD · 关于比较图形之间的差异（DWG 比较）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2D69E78D-5C82-464F-B864-CD29D5720EB9.htm"
  - title: "AutoCAD for Mac · COMPARE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E57ABE9-D22F-4CFD-A2CA-02499EBBAFC3.htm"
---

# DWG 比较、输入与快照

`COMPARE`（Mac **File → DWG Compare**）以打开的图形为当前图。选择第二个 DWG 显示 **DWG 比较**工具栏。

- 打开**设置**查看仅当前图、仅比较图和共有对象的颜色。切换类别可单独查看新增和缺失内容。

- 修订云线将邻近差异分组。调节云线边距，用前后箭头浏览更改集。可按需过滤文字和图案填充。

![仅当前图 · 仅比较图 · 差异集](./assets/controls.svg)

- 比较期间 `COMPAREIMPORT` 可选比较图独有对象。输入修改后的轮廓可能使旧轮廓同时保留。

- `COMPAREEXPORT` 将叠放的块和差异颜色写入快照 DWG。`COMPARECLOSE` 退出比较，已输入对象仍留在当前图。
