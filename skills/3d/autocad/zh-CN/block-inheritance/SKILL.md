---
name: autocad-block-inheritance
title: "块编辑器、0 层与参照特性"
description: "判断块内构件如何响应插入层与实例颜色。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["0 层", "BEDIT", "BE", "BSAVE", "BCLOSE", "ByLayer", "ByBlock"]
sources:
  - title: "AutoCAD · BEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D57D4195-72FC-4FA5-B9F4-E021291D808C.htm"
  - title: "AutoCAD · 块对象特性参考"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-25E9F20C-D146-426C-8815-37DF48D2D33F.htm"
  - title: "AutoCAD · 关于修改块定义"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BBD754F5-D51F-4692-8194-49E5B130CE68.htm"
  - title: "AutoCAD for Mac · BEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-DE7688D9-67B1-4C4F-B530-26FD7F0DBE0B.htm"
---

# 块编辑器、0 层与参照特性

`BEDIT`（`BE`）打开共享定义（Mac **Tools → Block Editor**）。选择定义，在特性中查看各构件的图层与颜色。

- **0 层 + 随层**使构件采用插入层特性。将块参照移至另一层会改变其外观。

- 块内命名层上的随层对象保留该层颜色和线型。插入层仍控制整个块参照的可见性。

![0 层 / 随层 · 参照 / 随块 · 命名层 / 随层](./assets/controls.svg)

- **随块**继承参照对应特性，包括单个实例上指定的颜色。若参照为随层，则由参照所在层提供该值。

- 显式指定的构件颜色固定。同一构件的颜色、线宽与线型可采用不同规则。

- `BSAVE` 将定义修改保存到图形，`BCLOSE` 退出。仅需改变一个实例颜色时，在特性中修改参照。
