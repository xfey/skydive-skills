---
name: rhino-mesh-repair
title: "网格修复、法线与网格布尔运算"
description: "按缺陷类型修复网格，选择输出网格分件的布尔运算。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["MeshRepair", "MeshBooleanUnion", "MeshBooleanDifference", "MeshBooleanIntersection", "MeshBooleanSplit", "ShowEdges", "网格布尔运算", "网格法线"]
sources:
  - title: "McNeel · Rhino 8 · MeshRepair"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/meshrepair.htm"
  - title: "McNeel · Rhino 8 · MeshBooleanUnion"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/meshboolean_commands.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/showedges.htm"
---

# 网格修复、法线与网格布尔运算

打开**网格修复** `_MeshRepair` 面板，选取网格并检查。错误统计区分网格面问题与连接问题。

- 移除重复或退化的网格面。非流形边缘要看相连各面再删除多余面。近邻点用**对齐顶点**，错位接缝用**衔接边缘**。

- 点**修复**后点**下一步**进入高级工具。选定洞口用**填补一个洞**，也可**嵌入单一面**。**填补全部的洞**会同时封闭需要保留的边界。用**统一网格法线**使相邻面的顶点顺序一致。

![网格修复、法线与网格布尔运算 · 外露边界 / 补面 / 法线](./assets/controls.svg)

- 在**网格 → 网格布尔运算**用**联集** `_MeshBooleanUnion` 合并体积。**差集** `_MeshBooleanDifference` 先选被减组，再选切割组。

- **交集** `_MeshBooleanIntersection` 保留公共体积，**布尔运算分割** `_MeshBooleanSplit` 输出分离网格。用**显示边缘** `_ShowEdges` 检查新接缝并重新检查网格。
