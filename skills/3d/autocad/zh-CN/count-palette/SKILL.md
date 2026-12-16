---
name: autocad-count-palette
title: "计数区域、实例复核与计数表"
description: "查看高亮实例并将选定计数插入图形。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["计数选项板", "COUNT", "COUNTLIST", "REGEN"]
sources:
  - title: "AutoCAD · COUNT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3A0C3460-6ABC-4D13-BF1F-D2BFCD399851.htm"
  - title: "AutoCAD · COUNTLIST（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-86778E28-1E40-4C06-80E8-FDEF2F0E3D38.htm"
  - title: "AutoCAD · 快速计数块"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-D5D02903-27D4-4AF0-AAE6-82CF97C7E411.htm"
  - title: "AutoCAD for Mac · COUNTLIST (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-DA246E07-6D5A-4968-9A09-5F855D7C660C.htm"
---

# 计数区域、实例复核与计数表

`COUNTLIST` 从**视图 → 选项板 → 计数**打开计数选项板（Mac **Window → Count**），列出当前模型的块及数量。

- 选块名高亮实例。也可选择样本后用**计数选择**或运行 `COUNT`（Mac **Tools → Count**）。

- 指定对角点定义矩形计数区域，**多边形**沿自定轮廓限定范围，**整个模型空间**恢复全范围。

![模型 / 6 · 计数区域 / 4 · 按类型 / 3 + 1](./assets/controls.svg)

- 使用计数工具栏箭头逐个定位高亮实例。打开错误列表查看重叠、分解或重命名的候选项。

- **插入计数字段**放置当前计数，用 `REGEN` 刷新。在选项板选**创建表**，勾选所需块并指定表格位置。
