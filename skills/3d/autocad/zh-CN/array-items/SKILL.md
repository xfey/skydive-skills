---
name: autocad-array-items
title: "阵列源编辑与项目替代"
description: "传播源修改，替换指定项目并重置例外。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["项目替代", "ARRAYEDIT", "ARRAYASSOCIATIVITY", "ARRAYCLOSE", "EXPLODE"]
sources:
  - title: "AutoCAD · ARRAYEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BD2D21A1-ED66-4A1A-B1DE-551D41C5D7E3.htm"
  - title: "AutoCAD · ARRAYASSOCIATIVITY（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-298A0544-E6C3-496F-9FA1-12AEC2FF5647.htm"
  - title: "AutoCAD for Mac · ARRAYEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1D0F6016-F4DC-44BA-A517-B116D8CFC141.htm"
---

# 阵列源编辑与项目替代

`ARRAYEDIT` 接受关联阵列。Windows 选中阵列显示**阵列编辑器**控件，Mac 工具集用 **Drafting → Modify → Array Edit**。

- 在整个阵列上修改行数或间距。Windows 用 **Ctrl+单击** 选中单个项目，仅移动、旋转或删除该项。

- **来源**提示选择项目。在位编辑几何对象后用 `ARRAYCLOSE` → **保存**，所有使用该源的项目同时更新。

![编辑源 · 替换单项 · 重置项目](./assets/controls.svg)

- **替换**依次指定替换对象、基点和目标项目。基点应与原锚点对应以防错位。

- **重置**恢复删除的项目并清除整个阵列的单项替代，保留当前源定义。

- `EXPLODE` 将阵列分解为独立对象，随后无法再用阵列夹点、源联动和重置。
