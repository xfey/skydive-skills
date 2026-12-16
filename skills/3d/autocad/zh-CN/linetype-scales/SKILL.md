---
name: autocad-linetype-scales
title: "模型与图纸空间的线型比例"
description: "判断虚线显示为实线的原因，统一不同视口的线型节距。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["线型比例", "LTSCALE", "LT", "LTS", "REA", "CELTSCALE", "MSLTSCALE", "PSLTSCALE", "LINETYPE", "REGENALL"]
sources:
  - title: "AutoCAD · LTSCALE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-47B3793A-37BF-45FC-94CB-670433ADD366.htm"
  - title: "AutoCAD · CELTSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ECE175AB-AB7B-4DEC-9CEC-D5D67AF9310B.htm"
  - title: "AutoCAD · MSLTSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-023B046C-56EA-463C-A867-DF713666A69E.htm"
  - title: "AutoCAD · PSLTSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-23EA4D64-AE7D-41E5-A8D0-20F060313D62.htm"
  - title: "AutoCAD for Mac · LINETYPE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1D3817A0-C5C7-4D52-99A9-F0922F09D4CD.htm"
---

# 模型与图纸空间的线型比例

`LINETYPE`（`LT`） → **加载**导入线型（Mac **Format → Linetype**）。可赋给图层并让对象随层，或直接赋给对象。

- `LTSCALE`（`LTS`）按全局比例缩放线型图案长度。减小其值可在短线段上显示更多周期。

- `CELTSCALE` 初始化新对象比例。已有对象在特性中改**线型比例**。全局 0.5 × 对象 2 得 1。

![因子 / 0.5 · 因子 / 1 · 因子 / 2](./assets/controls.svg)

- `MSLTSCALE=1` 在模型选项卡中应用当前注释比例。0 取消这项附加缩放。

- `PSLTSCALE=1` 按图纸单位统一布局视口的虚线长度。0 允许视口缩放影响打印节距。

- 修改比例或视口缩放后运行 `REGENALL`（`REA`）。每个布局可分别保存 `PSLTSCALE`。
