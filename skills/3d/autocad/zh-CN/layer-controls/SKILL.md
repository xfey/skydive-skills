---
name: autocad-layer-controls
title: "图层可见性、锁定与打印"
description: "分别控制显示、重生成、编辑和输出。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图层特性管理器", "LAYER", "LA", "LAYLOCKFADECTL"]
sources:
  - title: "AutoCAD · LAYER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9123091A-2DCB-4DE8-983C-F7CA38FA67BE.htm"
  - title: "AutoCAD · 图层特性管理器"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD · 关于图层"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6B3E3B5D-3AE2-4162-A5FE-CFE42AB0743B.htm"
  - title: "AutoCAD for Mac · LAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9123091A-2DCB-4DE8-983C-F7CA38FA67BE.htm"
---

# 图层可见性、锁定与打印

`LAYER`（`LA`）在 Windows 打开**常用 → 图层 → 图层特性**。Mac 用 **Format → Layers**（**⌘4**）打开图层选项板。

- **新建图层**继承选中行的特性。命名并设置颜色、线型与线宽，再**置为当前**以绘制新对象。

- **关闭**使图层隐藏且不打印。频繁切换时可用灯泡图标，该层仍参与重生成。

![可编辑 / 打印 · 锁定 / 打印 · 显示 / 不打印](./assets/controls.svg)

- **冻结**排除显示、打印和重生成。解冻可能触发重生成。要冻结当前层须先切换到其他层。

- **锁定**保留显示与对象捕捉并阻止修改。`LAYLOCKFADECTL` 调整屏幕淡显程度，不影响打印深浅。

- 关闭**打印**可让辅助层仅在屏幕显示。启用打印也无法输出已关闭或冻结的图层。
