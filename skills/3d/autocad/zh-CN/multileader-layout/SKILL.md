---
name: autocad-multileader-layout
title: "多重引线对齐与合并"
description: "分布独立标签，或将多个块符号集中到一根引线。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["合并多重引线", "MLEADERALIGN", "MLA", "MLC", "MLEADERCOLLECT"]
sources:
  - title: "AutoCAD · MLEADERALIGN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-14A45038-97CF-4583-9803-75EECF72CD13.htm"
  - title: "AutoCAD · MLEADERCOLLECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CFD5E822-9F89-475D-8724-E0843EE4C5D4.htm"
  - title: "AutoCAD for Mac · MLEADERCOLLECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-CFD5E822-9F89-475D-8724-E0843EE4C5D4.htm"
---

# 多重引线对齐与合并

`MLEADERALIGN`（`MLA`）位于**注释 → 引线 → 对齐**。选择已有多重引线，按 **Enter** 并选择对齐基准引线。

- 从基准指定方向。**使用当前间距**保留原间隔。**指定间距**控制内容范围之间的净距。

- **分布**使内容在两点之间均布。**使引线线段平行**协调各引线末段方向。

![独立标签 · 对齐 / 分布 · 合并 / 块](./assets/controls.svg)

- `MLEADERCOLLECT`（`MLC`）（Mac **Modify → Object → Multileader → Collect**）要求内容为块。文字型多重引线可分别对齐。

- 选**水平**、**垂直**或**缠绕**，再按左上角定位组合。合并后的符号共用一条引线。
