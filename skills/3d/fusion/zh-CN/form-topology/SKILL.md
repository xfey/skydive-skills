---
name: fusion-form-topology
title: "T-Spline 桥接、焊接、锐化与 B-Rep 转换"
description: "连接开放边界、控制锐度，在转换前处理相交边。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["桥接", "焊接顶点", "锐化", "BRep"]
sources:
  - title: "Autodesk Fusion · T-Spline 面和边之间的桥接"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-F9C5EF6F-3C26-4C6E-82B7-3DEAE5B97882.htm"
  - title: "Autodesk Fusion · 合并 T-Spline 实体上的顶点"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-7D4E313C-DD4A-4D01-A1BC-066865B16DC2.htm"
  - title: "Autodesk Fusion · 锐化 T-Spline 实体的边"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-B9D4880F-C1B5-4C20-AD18-6628D8C834A3.htm"
  - title: "Autodesk Fusion · 取消锐化 T-Spline 实体的边"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/FRM-UNCREASE.htm"
  - title: "Autodesk Fusion · 转换参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sculpt/files/GUID-05F58BC6-C2E8-4965-8CA8-E370CED415A5.htm"
---

# T-Spline 桥接、焊接、锐化与 B-Rep 转换

在**造型 → 修改**中，根据缺口是否需要新面或重合顶点是否需要合并来选择工具。

- **桥接**跨接两组边界。两侧边数应相等或成整数倍。设置面数并预览连接。对应关系交叉时选**反向**，需要引导走向时选**跟随曲线**。

- **焊接顶点**把点合到指定顶点或中点。**焊接至公差**可能同时合并多对相近点，可将选区限制在接缝处。

![控制网格的编辑](./assets/controls.svg)

- **锐化**让选定边变尖，无须插入支撑边环。**取消锐化**恢复平滑插值，网格拓扑保持不变。

- 用**造型 → 实用程序 → 转换 → T-Spline 转换为 BRep**。有效闭合造型生成实体，开放造型生成曲面体。转换失败时可用方体模式查找交叉边，分开后重试。
