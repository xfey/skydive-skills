---
name: fusion-mesh-convert
title: "面组与面状、棱柱体网格转换"
description: "对网格分区，选择保留三角面或重建大面的边界表示。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["转换网格", "生成面组", "棱柱体"]
sources:
  - title: "Autodesk Fusion · 在网格实体上生成面组"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-GENERATE-FACE-GROUPS.htm"
  - title: "Autodesk Fusion · 将网格实体转换为实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-CONVERT-TO-SOLID.htm"
  - title: "Autodesk Fusion · 修复网格实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-REPAIR.htm"
---

# 面组与面状、棱柱体网格转换

在**设计 → 网格**中用**准备 → 修复**检查闭合状态。封闭网格可转换成实体，开放网格得到曲面体。

- **准备 → 生成面组**将网格分区。**快速**可调**角度阈值**和**最小面组大小**，**精确**使用**边界公差**。

- 使面组与预期表面对应后执行**修改 → 转换网格**。**面状**为每个网格面创建独立的 B-Rep 面，平面内的对角边也会保留。

![同一平面网格区域](./assets/controls.svg)

- **棱柱体**把机械几何形状上的面组整合成较大的面。单个平面仍有碎面时可调整面组再计算。

- **操作 → 参数化**保留上游依赖。**基础特征**保存独立转换结果，源网格后续修改不会传递。
