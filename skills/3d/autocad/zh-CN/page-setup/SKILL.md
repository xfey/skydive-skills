---
name: autocad-page-setup
title: "命名页面设置与打印参数"
description: "保存打印设备、图纸、区域与比例设置并跨布局复用。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["页面设置管理器", "PAGESETUP", "PLOT"]
sources:
  - title: "AutoCAD · PAGESETUP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F5AFE4EB-9A1D-4938-AE4F-F37FD5587DE3.htm"
  - title: "AutoCAD · PLOT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-89A23BE8-5844-49F1-A7AB-1DBCF2D75A4F.htm"
  - title: "AutoCAD · 关于设置打印比例"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-89604826-0B55-4994-8214-1CA93FA66985.htm"
  - title: "AutoCAD for Mac · PAGESETUP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-F5AFE4EB-9A1D-4938-AE4F-F37FD5587DE3.htm"
  - title: "AutoCAD for Mac · PLOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-89A23BE8-5844-49F1-A7AB-1DBCF2D75A4F.htm"
---

# 命名页面设置与打印参数

`PAGESETUP` 从布局选项卡快捷菜单打开**页面设置管理器**（Mac **File → Page Setup Manager**）。用**新建**基于已有设置创建命名设置。

- 先选打印机或 PDF 设备，再选支持的图纸尺寸与方向。可打印区域取决于设备边距。

- 已排版图纸选**打印范围 → 布局**，按 **1:1** 打印。模型比例由各视口控制。模型出图可选**窗口**或**范围**并指定比例。

![图纸边距 · 布局 / 1:1 · 窗口 / 布满](./assets/controls.svg)

- **布满图纸**按可打印区域自动缩放。定比出图时关闭。指定打印样式表与线宽选项。

- **置为当前**将设置应用于布局。`PLOT`（Mac **⌘P**，Windows **Ctrl+P**）→ **预览**查看实际裁切、方向与样式。
