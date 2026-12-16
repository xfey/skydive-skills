---
name: autocad-block-attributes
title: "属性定义、实例值与同步"
description: "分别管理标记、提示、默认值与单个参照的属性值。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["属性定义", "ATTDEF", "ATT", "EATTEDIT", "BATTMAN", "ATTSYNC", "BLOCK", "ATTDIA", "BEDIT"]
sources:
  - title: "AutoCAD · ATTDEF（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-19B6B720-B40B-42B6-A521-888C1A383F34.htm"
  - title: "AutoCAD · “属性定义”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-92A7CE9D-2E1C-415E-A1BF-5CB35D5E2D38.htm"
  - title: "AutoCAD · EATTEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-5878AFFC-100D-4D6E-BFA2-A08BF68A11B1.htm"
  - title: "AutoCAD · BATTMAN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-40613EEB-3049-4B39-AD1D-457146EEE0CB.htm"
  - title: "AutoCAD · ATTSYNC（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-56B14079-250B-4C99-AB3D-F95BA1C32AB7.htm"
---

# 属性定义、实例值与同步

`ATTDEF`（`ATT`）打开**属性定义**（Mac **Draw → Block → Define Attributes**）。设置唯一且无空格的**标记**、**提示**和**默认**值。

- **不可见**保留数据但不显示。**固定**锁定值，**预设**在命令行插入时接受默认值（`ATTDIA=0`）。参与动态动作时锁定位置。

- 放置定义并将它纳入 `BLOCK` 选择集。各插入实例可在同一标记下保存不同的可编辑值。

![标记 / ID · 实例 / 07 · 实例 / 08](./assets/controls.svg)

- `EATTEDIT` → 拾取参照。**增强的属性编辑器**修改该实例的值、文字选项或特性。

- `BATTMAN`（**块属性管理器**）可编辑定义、调整提示顺序并同步参照。只改默认值会保留已赋值。

- 用 `BEDIT` 重定义后，`ATTSYNC` → **名称**或**选择**更新现有参照。对应值保留，实例格式替代和扩展数据可能被清除。
