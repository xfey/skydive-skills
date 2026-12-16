---
name: autocad-xclip
title: "XCLIP 边界与反向剪裁"
description: "控制参照边界内外的显示和边框打印。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["反向剪裁", "XCLIP", "XC", "XCLIPFRAME", "FRAME"]
sources:
  - title: "AutoCAD · XCLIP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-104EDB9F-F025-4F67-B5C9-B3F174CFE2F3.htm"
  - title: "AutoCAD · XCLIPFRAME（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-DA921BBF-A545-4144-A63D-D866772C3759.htm"
  - title: "AutoCAD · 关于剪裁外部参照和块"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-58C43BAA-B13F-479F-BA00-932BB75AD2C6.htm"
  - title: "AutoCAD for Mac · XCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-104EDB9F-F025-4F67-B5C9-B3F174CFE2F3.htm"
---

# XCLIP 边界与反向剪裁

`XCLIP`（`XC`） → 选择 DWG 外部参照或块参照 → **Enter → 新建边界**。遮罩作用于该实例，源几何对象保持完整。

- **矩形**指定对角点，**多边形**指定至少三点。**选择多段线**接受由直线段组成且不自交的轮廓。

- 常规剪裁显示内部。**反向剪裁**或边界箭头夹点可交换内外。拖动顶点夹点重塑遮罩。

![关闭 · 显示内部 · 反向剪裁](./assets/controls.svg)

- **关**保留边界并显示整个参照，**开**恢复剪裁，**删除**清除边界以便重新定义。

- `XCLIPFRAME` 为 0 隐藏，1 显示且打印，2 显示但不打印。全局变量 `FRAME` 会替代边框设置，宜先设全局再设单项。
