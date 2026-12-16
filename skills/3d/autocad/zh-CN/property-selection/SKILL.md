---
name: autocad-property-selection
title: "快速选择与选择类似对象"
description: "按特性条件过滤，或按样本的图层、样式与名称匹配。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["快速选择", "QSELECT", "SELECTSIMILAR", "SELECTSIMILARMODE"]
sources:
  - title: "AutoCAD · QSELECT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-40893D34-ADBE-406A-8993-9035F2771F1D.htm"
  - title: "AutoCAD · “快速选择”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-84E1116E-DEAE-4A0B-9364-F61DACF5C300.htm"
  - title: "AutoCAD · SELECTSIMILAR（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C160A9C9-1287-4111-8D27-05AFBAA7C29F.htm"
  - title: "AutoCAD · SELECTSIMILARMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B5E03A31-ADA0-4374-B75E-0F3D26F4EB49.htm"
  - title: "AutoCAD for Mac · About Selecting Objects Based on Shared Properties"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-FBBA809F-9BD4-4A34-B671-0B8A920B18A4.htm"
---

# 快速选择与选择类似对象

`QSELECT`（**快速选择**）无需样本即可建立选择集。Windows 用**常用 → 实用工具 → 快速选择**或“特性”选项板中的按钮。

- **应用到**选整个图形或当前选择。先选**对象类型**，使**特性**列出相应字段。

- 选运算符和值。**包括在新选择集中**保留匹配项，**排除在新选择集之外**保留其余对象。**附加到当前选择集**可取并集。

![全部对象 · 类型 / 圆 · 类型与颜色](./assets/controls.svg)

- 求交集时对当前选择再过滤一次，取消附加。块参照内部的嵌套对象不在过滤范围内。

- `SELECTSIMILAR` → **设置**控制样本匹配条件。也可选样本后右击**选择类似对象**。对象类型始终参与匹配。

- `SELECTSIMILARMODE` 默认 130，即图层 (2) 加参照名 (128)。加 1 比较颜色，加 64 比较对象样式。0 只比较类型。
