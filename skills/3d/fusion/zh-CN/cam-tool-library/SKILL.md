---
name: fusion-cam-tool-library
title: "刀具库几何形状、夹头与切削数据"
description: "区分刀具切削尺寸与装夹伸出长度，保存多组进给和转速预设。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["刀具库", "夹头", "切削数据"]
sources:
  - title: "Autodesk Fusion · 刀具库"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-TOOL-LIBRARY-OVERVIEW.htm"
  - title: "Autodesk Fusion · 使用刀具库"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-TOOL-LIBRARY-SELECTION.htm"
  - title: "Autodesk Fusion · 使用刀具"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-WORK-WITH-LIB-TOOLS.htm"
  - title: "Autodesk Fusion · 铣削或孔加工刀具参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUID-A0197982-0082-45AF-B848-8D62CAF57C49.htm"
---

# 刀具库几何形状、夹头与切削数据

打开**制造 → 管理 → 刀具库**。**文档**包含打开文件中的刀具，**本地**和**云**可保存复用刀具库。

- 按刀具类型和直径筛选 **Fusion 库**。把刀具复制到可写库，或选**新建刀具**定义刀具。

- 设置直径、刀刃数量、转角半径和刀刃长度。**夹头下方的长度**表示从夹头伸出的距离，可大于切削刃长度。

![刀具部件尺寸](./assets/controls.svg)

- 定义**轴**段并选择**夹头**，使碰撞检查包含它们的外形。即使切削刃已让开，刀杆或夹头仍可能接近侧壁。

- 按用途保存**切削数据**。铣削进给速率（mm/min）等于每分钟转数 × 刀刃数 × 每齿进给量（mm）。在**后处理器**中指定 NC 输出的刀号与偏移。
