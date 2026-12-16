---
name: autocad-purge-overkill
title: "清理定义与删除重复对象"
description: "分开处理未使用的记录、重合线与重叠线段。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["重复对象", "PURGE", "PU", "OVERKILL"]
sources:
  - title: "AutoCAD · PURGE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D68BA47B-A79D-4F58-9715-0569CC24BCEF.htm"
  - title: "AutoCAD · OVERKILL（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-44B9ECFC-752C-4CC5-9DA3-84DBF3B17CA6.htm"
  - title: "AutoCAD · 关于清理未参照的图层、块和样式定义"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8411645E-618C-4081-8FE4-5E09B52BAEDF.htm"
  - title: "AutoCAD for Mac · OVERKILL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-FC876AF0-1D18-4EA5-A595-A43AA41668AC.htm"
---

# 清理定义与删除重复对象

`PURGE`（`PU`）列出未使用的图层、块、线型及样式等命名项目。展开类别可逐项清理。

- Windows **查找不可清理项目**说明剩余依赖。清理父块可能释放嵌套定义，可启用清理嵌套项目或再次运行。

- `OVERKILL`（Mac **Modify → Delete Duplicate Objects**）处理选定图形。公差 0 用于完全重复项，正公差可能合并相近对象。

![重复 / 2 → 1 · 局部重叠 · 首尾相接](./assets/controls.svg)

- **忽略对象特性**决定是否忽略图层、颜色或线型差异。不同层上的重合对象有不同用途时，不勾选图层。

- 分别设置合并局部重叠段或首尾相接段。优化多段线可删除冗余段。端点有特定用途时保留断点。
