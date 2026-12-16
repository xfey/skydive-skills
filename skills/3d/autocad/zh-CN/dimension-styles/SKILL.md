---
name: autocad-dimension-styles
title: "标注调整、单位与公差"
description: "区分标注图形比例、测量值换算与公差显示。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["公差", "DIMSTYLE", "D", "DIMSCALE", "DIMLFAC", "DIMALT", "DIMTOL"]
sources:
  - title: "AutoCAD · DIMSTYLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-39D6E54F-E12F-46A4-9DD1-68D9357289E4.htm"
  - title: "AutoCAD · “调整”选项卡（标注样式管理器）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-17FAE4A5-34C7-4D87-BFC5-E3791C083E73.htm"
  - title: "AutoCAD · “主单位”选项卡（标注样式管理器）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2D1177AB-3130-4522-A631-AA28493529DC.htm"
  - title: "AutoCAD · “公差”选项卡（标注样式管理器）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BE52ACEE-A046-412D-AEC8-593B9DEB674D.htm"
  - title: "AutoCAD for Mac · DIMSTYLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-39D6E54F-E12F-46A4-9DD1-68D9357289E4.htm"
---

# 标注调整、单位与公差

`DIMSTYLE`（`D`）打开**标注样式管理器**（Mac **Dimension → Dimension Style**）。可基于现有样式**新建**，或**修改**样式以统一更新引用。

- **调整**决定狭窄尺寸界线内的文字、箭头或两者是否外移。**文字**与**符号和箭头**控制字高和箭头大小。

- 全局比例（`DIMSCALE`）调整非注释性标注图形大小。注释性样式采用当前注释比例。两者均不改变实测距离。

![主单位 / mm · 换算单位 / in · 对称公差 / ±](./assets/controls.svg)

- **主单位**设置格式、精度、舍入和消零。测量单位比例（`DIMLFAC`）乘以线性读数。原单位显示用 1。

- **换算单位**增加第二种读数。毫米转英寸时使用 1/25.4 的换算因子，单独设置精度和位置。

- **公差**可选对称 (±)、极限偏差（分别设上下偏差）或界限（最大与最小尺寸）。公差精度单独设置。
