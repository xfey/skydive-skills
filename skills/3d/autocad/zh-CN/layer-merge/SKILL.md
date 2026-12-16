---
name: autocad-layer-merge
title: "置为当前与合并图层"
description: "区分切换新对象目标层与合并现有图形。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["合并图层", "LAYMCUR", "LAYMRG"]
sources:
  - title: "AutoCAD · LAYMCUR（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E44FA50E-DB98-48C4-AE6B-052ED7287497.htm"
  - title: "AutoCAD · LAYMRG（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7D66940F-EC67-4DEC-89BC-82B887EABD6E.htm"
  - title: "AutoCAD for Mac · LAYMCUR (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E44FA50E-DB98-48C4-AE6B-052ED7287497.htm"
  - title: "AutoCAD for Mac · LAYMRG (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-7D66940F-EC67-4DEC-89BC-82B887EABD6E.htm"
---

# 置为当前与合并图层

`LAYMCUR`（**将对象的图层置为当前**）按样本切换图层。Mac 用 **Window → Properties Inspector → Make Current**。

- 当前层控制多数新绘对象。样本和已有对象的图层归属保持不变。

- 仅移动部分对象时先选中，再在特性中选择图层（Mac **⌘5**，Windows **Ctrl+1**）。改绘图层前先取消选择。

![当前 / 仅新增 · 改层 / 所选对象 · 合并 / 整层](./assets/controls.svg)

- `LAYMRG` 通过对象或**名称**选择一个或多个源图层。按 **Enter** 结束源选择，再选单个目标层。

- 确认后源层上的所有对象移到目标层，原层被清理。点选对象仅用于指定整层。

- 随层分量采用目标层特性，显式颜色与线型可能保留。可在特性中单独查看。
