---
name: sketchup-entity-statistics
title: "实体信息、模型统计与清理"
description: "查看几何属性，区分未使用的定义和需要修复的几何体。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["实体信息", "统计信息", "清除未使用项", "修复问题"]
sources:
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/zh-cn/sketchup/inspecting-entity"
  - title: "SketchUp · Improving Performance"
    url: "https://help.sketchup.com/zh-cn/sketchup/improving-performance"
  - title: "SketchUp · Purging Unused Entities"
    url: "https://help.sketchup.com/zh-cn/3d-warehouse/purging-unused-entities"
  - title: "SketchUp · 绘制基本形状"
    url: "https://help.sketchup.com/zh-cn/sketchup/drawing-basic-shapes"
---

# 实体信息、模型统计与清理

右键**实体信息**，或打开**窗口 → 实体信息**（Windows **窗口 → 默认面板 → 实体信息**）。字段随选择类型变化。混选时仅显示共同属性。

- 多选面查看总**面积**，选一条边查看**长度**，选完整圆弧查看**半径**与**段数**。单击圆周可查看曲线属性，单击圆面则显示面积。

- **实体群组**或**实体组件**会显示**体积**。展开详情查看标记、实例名，以及可用的**隐藏、锁定、投射阴影、接收阴影**控件。

![实体信息  ·  单个实体 · 清理  ·  未引用的定义](./assets/controls.svg)

- **窗口 → 模型信息 → 统计信息**列出边、面和对象数量。评估复杂度时勾选**显示嵌套组件**，将定义内部的几何体计入。

- **清除未使用项**移除未被引用的定义、材质、标记与样式。隐藏实例仍引用其定义。清理素材库模型前，另存需要复用的资源。

- **修复问题**执行模型有效性修复。若仍无实体体积，需另查开边和内部面。有效的曲面模型也可能存在开放边界。
