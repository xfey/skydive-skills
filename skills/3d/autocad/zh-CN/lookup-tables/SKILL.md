---
name: autocad-lookup-tables
title: "查寻动作与反向查寻"
description: "将动态特性映射为命名行，或用夹点赋予整行参数。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["反向查寻", "BLOOKUPTABLE", "动态块", "BTABLE", "BPARAMETER", "BEDIT", "BACTIONBARMODE"]
sources:
  - title: "AutoCAD · BLOOKUPTABLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C894797E-3FC5-42AB-8C62-2971B68E6EB4.htm"
  - title: "AutoCAD · 关于查寻操作"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-AA47163A-9ECC-49FE-92DB-AB05D2691E1C.htm"
  - title: "AutoCAD · BTABLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CA2F55B9-5EE2-44FF-A3FD-673B84602BC2.htm"
  - title: "AutoCAD · BPARAMETER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
---

# 查寻动作与反向查寻

Windows 在 `BEDIT` 用 `BPARAMETER` 添加**查寻**参数。关联**查寻**动作打开**特性查寻表**。

- **添加特性**将已有距离、角度、翻转状态或可见性值加入输入列。在查寻列填入返回标签。

- 每行将一组输入映射到一个结果。未匹配的组合返回**不匹配**项，默认为**自定义**。

![输入 → 标签 · 反向 / 选择 B](./assets/controls.svg)

- 用**核查**查找空单元与冲突。确保各行唯一且标签无歧义，再在查寻列启用**允许反向查寻**。

- 选择夹点菜单项即可写入该行输入值。双击查寻动作可编辑。`BACTIONBARMODE=1` 时禁用 `BLOOKUPTABLE`。

- 含约束参数时用 `BTABLE` 建立**块特性表**。Mac 动作工具没有查寻表编写功能，需在 Windows 编辑该表。
