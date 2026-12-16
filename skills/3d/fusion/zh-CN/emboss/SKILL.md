---
name: fusion-emboss
title: "曲面上的凸雕与凹陷"
description: "将草图区域包覆到面上，控制对齐、法向与浮雕深度。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["凸雕", "凹陷", "相切链"]
sources:
  - title: "Autodesk Fusion · 凸雕实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-EMBOSS.htm"
  - title: "Autodesk Fusion · 凸雕参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-EMBOSS.htm"
---

# 曲面上的凸雕与凹陷

需要沿圆柱面等曲面压印轮廓时，选择**设计 → 实体 → 创建 → 凸雕**。

- 选择填充的**草图轮廓**。在内环周围分别选取区域以保留开口。激活**面**并选择承接曲面。

- **相切链**把选择扩展到相切连接的面。关闭后范围仅限于手动选取的面。

![相对原表面的浮雕深度](./assets/controls.svg)

- 用**水平距离**、**垂直距离**和**旋转角度**定位包覆图案。若图案落在另一侧，使用**反转法向**。

- 正**深度**通过**凸雕**添加材料，负深度通过**凹陷**去除材料。狭窄区域的偏移侧壁相交时可减小深度绝对值。
