---
name: autocad-sheet-sets
title: "图纸集管理器与布局归属"
description: "将多个 DWG 的布局组织为有编号的图纸列表。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图纸集管理器", "SHEETSET", "SSM", "DST"]
sources:
  - title: "AutoCAD · SHEETSET（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EF38E77D-1938-40EC-ACBE-2CC715AEC6E0.htm"
  - title: "AutoCAD · 图纸集管理器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9751A902-27DC-4BCD-8D3D-585478B213DD.htm"
  - title: "AutoCAD · 关于图纸集"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-34D889BC-19AD-4CD1-ADB1-F359D9B515FB.htm"
  - title: "AutoCAD · 关于页面设置和图纸创建样板"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-FBE7EA6E-4E78-4FDB-B758-45D5F6A395F2.htm"
  - title: "AutoCAD for Mac · SHEETSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C7807204-55D6-4A94-8AC7-F77821914F5B.htm"
---

# 图纸集管理器与布局归属

`SHEETSET`（`SSM`）打开**图纸集管理器**（Windows **Ctrl+4**，Mac 在 **Window** 下用 **⌘8**）。每张图纸对应 DWG 中的一个布局。

- 打开 `.dst` 图纸集。DST 保存组织结构和链接，几何图形和布局存放在引用的图形文件中。

- Windows 从**图纸列表**的图纸集控件选**新建图纸集**。可从现有图形选择布局，或基于样例图纸集复用结构。

![DWG 布局 · DST / 子集 · 图纸顺序](./assets/controls.svg)

- 右击图纸集或子集 → **将布局作为图纸输入**加入现有布局。**新建图纸**采用特性中的图纸创建样板与存储位置。

- 用**重命名和重新编号**并拖动排列出图顺序。双击图纸打开相应布局。可发布选定子集或整个图纸集。
