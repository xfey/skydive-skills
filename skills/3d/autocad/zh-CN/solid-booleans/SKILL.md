---
name: autocad-solid-booleans
title: "实体布尔运算与剖切"
description: "保留合并体、差集或公共体积，并用平面分割实体。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["布尔运算", "UNION", "UNI", "SU", "IN", "SL", "SUBTRACT", "INTERSECT", "SLICE"]
sources:
  - title: "AutoCAD · UNION（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C38426A3-B4CA-4788-A6B9-F132DD705CA0.htm"
  - title: "AutoCAD · SUBTRACT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-14872FC1-8827-4D3B-978E-20936F9A78E5.htm"
  - title: "AutoCAD · INTERSECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-904008EB-D92A-4B69-B79F-6C3A033DB3DF.htm"
  - title: "AutoCAD · SLICE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-27593C5E-4B89-41F2-872B-927D69517CBF.htm"
  - title: "AutoCAD for Mac · SLICE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-27593C5E-4B89-41F2-872B-927D69517CBF.htm"
---

# 实体布尔运算与剖切

Windows 在三维建模工作空间用**实体 → 布尔运算**，Mac 用 **Modify → Solid Editing**。斜视检查实体是否真正相交，区分体积重叠与投影交叉。

- `UNION`（`UNI`）将选定实体组成复合实体。互不接触的部分也可属于同一结果对象。

- `SUBTRACT`（`SU`）→ 选被减实体 → **Enter** → 选减去的实体 → **Enter**。第二组会被用掉。颠倒选择集会改变结果。

![并集 / A ∪ B · 差集 / A − B · 交集 / A ∩ B](./assets/controls.svg)

- `INTERSECT`（`IN`）仅保留所有选定实体共有的体积。仅面接触没有公共体积。共面面域可做相应面积运算。

- `SLICE`（`SL`，Mac **Modify → 3D Operations → Slice**）可用三点、主平面或平面对象定义剪切平面。点选保留侧或选**两侧**。
