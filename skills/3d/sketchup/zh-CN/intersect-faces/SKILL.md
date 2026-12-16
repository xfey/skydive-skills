---
name: sketchup-intersect-faces
title: "面相交与编辑范围"
description: "选择参与相交的面，并控制交线落在哪个群组内。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["面相交", "与模型相交", "与上下文相交", "与选定对象相交"]
sources:
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/zh-cn/context-menu-items-entities"
  - title: "SketchUp · 使用实体工具为复杂的 3D 形状建模"
    url: "https://help.sketchup.com/zh-cn/sketchup/modeling-complex-3d-shapes-solid-tools"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/zh-cn/sketchup/dividing-splitting-and-exploding-lines-and-faces"
---

# 面相交与编辑范围

先进入需要接收交线的群组，再选面并右键**面相交**。从外部选关闭的群组执行，交线可能留在定义之外。

- **与模型相交**将选区与模型中穿过它的几何体求交。独立群组可以提供切割面，同时保留自身结构。

- **与上下文相交**把候选范围限制在当前编辑环境。在群组内使用可排除群组外的周边几何体。

![与模型相交  ·  穿插实体 · 活动群组内的交线](./assets/controls.svg)

- **与选定对象相交**（With Selection 或 With Selected）只处理选区。调用前把两组面都选上，其他穿插面不会生成切线。

- 交线闭合即可分割面。隐藏切割体，选中围合的面片，删除多余部分。开放曲面无需形成实体也能参与相交。

- 单击一侧仍选中两边时，检查交线是否断开或位于面所在层级之外。重新进入目标群组，对其中的面求交。
