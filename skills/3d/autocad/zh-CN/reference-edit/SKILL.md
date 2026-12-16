---
name: autocad-reference-edit
title: "在位编辑参照与工作集"
description: "参照主图进行编辑，或单独打开源图并重载。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["工作集", "REFEDIT", "REFSET", "REFCLOSE", "XOPEN", "XREF"]
sources:
  - title: "AutoCAD · REFEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2DF3CF4E-63AC-45DF-8E8E-E6912215EEFF.htm"
  - title: "AutoCAD · REFSET（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B441D1B3-A1F6-49F7-A43F-B74DB39FAAA2.htm"
  - title: "AutoCAD · REFCLOSE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F75E70EF-31EB-4F69-9FB9-9BBA1EC41EEF.htm"
  - title: "AutoCAD · XOPEN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6CD56F5F-AB89-482C-B1DC-57A95987ABED.htm"
  - title: "AutoCAD for Mac · REFEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2DF3CF4E-63AC-45DF-8E8E-E6912215EEFF.htm"
---

# 在位编辑参照与工作集

`REFEDIT`（Mac **Tools → Edit Xref In-place**）选块或 DWG 参照。在**参照编辑**中选目标嵌套定义。

- 可自动选嵌套对象或按提示选子集。可编辑对象组成**工作集**，淡显的背景仍可用于对齐。

- `REFSET` → **添加**会在保存时把主图对象转入参照。**删除**可能将对象从保存的参照中移除。这些操作改变对象归属。

![主图与参照 · 在位编辑 / 工作集 · 单独打开 / 源图](./assets/controls.svg)

- `REFCLOSE` → **保存**写回块定义或源 DWG。**放弃**取消在位修改。其他引用源文件的图形重载后可见已保存更改。

- `XOPEN` 在独立窗口打开参照图形。按提示选择嵌套文件，保存源图，然后在主图的 `XREF` 中**重载**。
