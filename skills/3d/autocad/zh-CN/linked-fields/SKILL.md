---
name: autocad-linked-fields
title: "对象字段与更新事件"
description: "在文字中引用实测特性并控制重算时机。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["插入字段", "FIELD", "UPDATEFIELD", "FIELDEVAL"]
sources:
  - title: "AutoCAD · FIELD（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-742C92C3-1284-4722-B650-C46F9191C701.htm"
  - title: "AutoCAD · UPDATEFIELD（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2B47D62E-19D0-4CA5-9AAC-1946132D2F62.htm"
  - title: "AutoCAD · FIELDEVAL（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EF5D2DDE-A170-4BB4-8F76-7F3FAFE30E56.htm"
  - title: "AutoCAD for Mac · FIELD (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-742C92C3-1284-4722-B650-C46F9191C701.htm"
---

# 对象字段与更新事件

`FIELD` 创建含字段的多行文字。在已有文字编辑器中将光标定位后选**插入字段**。表格单元也可容纳字段。

- 选择**对象 → 对象**，单击**选择对象**并拾取图形。闭合多段线可选面积，直线可选长度。

- 设置数字格式和精度。**其他格式**可加转换因子与后缀。mm² 转 m² 使用 0.000001。

![面积 / 60 × 40 · 修改 / 80 × 40 · 更新 / 3200](./assets/controls.svg)

- `UPDATEFIELD` → 选含字段的文字或表格 → **Enter** 计算引用。源对象删除后可能显示井号，可编辑字段重新指定对象。

- `FIELDEVAL` 位值为打开 1、保存 2、打印 4、电子传递 8、重生成 16。默认 31 全部启用。日期字段需用 `UPDATEFIELD` 更新。
