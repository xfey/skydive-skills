---
name: autocad-smart-dimensions
title: "智能 DIM 预览与关联测量"
description: "按几何对象推断标注类型，重新关联脱离的尺寸界线原点。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["关联标注", "DIM", "DRE", "DIMASSOC", "DIMREASSOCIATE", "DIMALIGNED"]
sources:
  - title: "AutoCAD · DIM（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-45C1A271-9650-4927-858F-B3BDB19B3E6C.htm"
  - title: "AutoCAD · DIMASSOC（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D77085A3-6E4C-4C18-AD70-21F54ED72492.htm"
  - title: "AutoCAD · DIMREASSOCIATE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8CD54B4A-4BA6-40E8-819D-DDBC013114B8.htm"
  - title: "AutoCAD for Mac · DIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-45C1A271-9650-4927-858F-B3BDB19B3E6C.htm"
---

# 智能 DIM 预览与关联测量

`DIM` 位于**注释 → 标注 → 标注**（Mac **Dimension → Dimension**）。光标悬停对象时预览合适的标注类型。

- 选直线或捕捉两个尺寸界线原点。向上或向侧面移动得到水平或垂直投影。用 `DIMALIGNED` 得到斜向实长。

- 悬停圆弧或圆可放置半径或直径标注。选**角度**后拾取两边，在所需扇区放置尺寸弧。

![水平 / 80 · 垂直 / 60 · 对齐 / 100](./assets/controls.svg)

- `DIMASSOC` 控制新标注。2 关联几何对象，1 创建非关联的单个标注，0 创建分解的基本对象。

- 文字替代中保留 `<>` 可显示实测数值，例如 `<> mm`。固定文字可能掩盖后续尺寸变化。

- `DIMREASSOCIATE`（`DRE`） → 选标注 → 按提示将各原点捕捉到目标对象。单改 `DIMASSOC` 不会修复已有链接。
