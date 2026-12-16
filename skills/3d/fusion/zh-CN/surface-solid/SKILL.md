---
name: fusion-surface-solid
title: "缝合、取消缝合、加厚与替换面"
description: "闭合曲面包络、给开放曲面添加厚度，或改变已有实体边界。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["缝合", "取消缝合", "加厚", "替换面"]
sources:
  - title: "Autodesk Fusion · 缝合曲面体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-STITCH.htm"
  - title: "Autodesk Fusion · 取消缝合面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-UNSTITCH.htm"
  - title: "Autodesk Fusion · 加厚曲面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-471827A2-EDAE-411B-A1F5-C87B54615D53.htm"
  - title: "Autodesk Fusion · 替换面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/GUID-CA081251-AA0B-46DC-BD14-D95886B4B0F8.htm"
---

# 缝合、取消缝合、加厚与替换面

**曲面 → 修改 → 缝合**合并相邻曲面。外壳无缝闭合时自动形成实体。

- 选曲面体。绿色边在**公差**内。展开**未缝合的边**定位缺口。超过预期公差的间隙可用延伸、修剪或面片修补。

- **曲面 → 修改 → 取消缝合**分离选定面。打开封闭实体后得到曲面，可修整后再次缝合。

![从曲面到实体](./assets/controls.svg)

- **实体 → 创建 → 加厚**偏移曲面并封闭周边。设**厚度**，选择**一侧**或**对称**，再选实体操作。

- **实体 → 修改 → 替换面**把实体延伸或修剪到目标曲面。先选源面，目标面必须覆盖待替换的整个区域。
