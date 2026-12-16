---
name: fusion-shell-draft
title: "抽壳偏移与拔模基准"
description: "在添加壁厚或倾斜侧面时确定保持不变的边界。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["抽壳", "拔模", "分模线"]
sources:
  - title: "Autodesk Fusion · 抽壳实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-83A14252-0009-42AA-AE7E-435F595DE41B.htm"
  - title: "Autodesk Fusion · 创建拔模"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-83C650C2-E602-4BBC-AC9A-AB9A96F07B72.htm"
  - title: "Autodesk Fusion · 拔模参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-DRAFT.htm"
---

# 抽壳偏移与拔模基准

在**设计 → 实体 → 修改**中，**抽壳**偏移壁面，**拔模**改变壁面相对开模方向的倾角。

- 在**抽壳**中选择要移除的面形成开口。直接在浏览器选实体则保留所有外表面，内部形成封闭空腔。

- **内侧**保持外包络，**外侧**向外增厚，**两侧**在原表面内外分别加厚。偏移量达到小圆角半径时，内侧圆角可能消失。

![修改后的截面](./assets/controls.svg)

- 在**拔模 → 固定平面**中选参照平面及侧面。侧面在该平面上的截线保持不变。原本直立的侧面高 h，倾角 α 对应横向变化 h × tan(α)。

- **分模线**以选定边划分拔模区域。设置**开模方向**和拔模侧，反转角度可改变扩宽的一端。
