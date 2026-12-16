---
name: autocad-trim-extend
title: "修剪与延伸的快速和标准模式"
description: "限定剪切边，扫过多个目标，使用假想交点。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["剪切边", "TRIM", "TR", "EX", "EXTEND", "TRIMEXTENDMODE", "EDGEMODE"]
sources:
  - title: "AutoCAD · TRIM（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B1A185EF-07C6-4C53-A76F-05ADE11F5C32.htm"
  - title: "AutoCAD · EXTEND（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-89DD7B0F-F4F1-410D-9A3A-5847CA5F8744.htm"
  - title: "AutoCAD · TRIMEXTENDMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-52B3803E-FADC-4D7B-9BF2-A176C7FB7535.htm"
  - title: "AutoCAD · EDGEMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ED7D2A22-0C65-49C3-A58E-D10A3BECBE57.htm"
  - title: "AutoCAD for Mac · TRIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9BDDB7BC-14A3-490E-BE82-1A00182F94CC.htm"
---

# 修剪与延伸的快速和标准模式

`TRIM`（`TR`）和 `EXTEND`（`EX`）位于**常用 → 修改**（Mac **Modify → Trim / Extend**）。拾取要去掉的部分或要延长的一端。

- **模式 → 快速**（`TRIMEXTENDMODE=1`）将所有适用对象作为边界。拾取无法修剪的对象可能将其整条删除。

- **标准** (0) 先提示指定剪切边或边界边。选边后按 **Enter**，再选目标。直接按第一次 **Enter** 使用所有边。

![剪切侧 / TR · 指定端 / EX · 假想边 / 1](./assets/controls.svg)

- 拾取时按住 **Shift** 临时互换修剪与延伸。快速模式可拖出徒手路径，也可单击两个空白点栏选。

- **栏选**可穿过多个目标。路径穿过待删部分或靠近待延伸端点。**放弃**撤销上次修改。

- **边 → 延伸**（`EDGEMODE=1`）使用边界的假想延长线。**不延伸** (0) 要求边界实际到达该处。
