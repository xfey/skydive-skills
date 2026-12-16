---
name: tableau-viz-tooltip
title: "工具提示中的可视化及其尺寸与筛选字段"
description: "在工具提示中嵌入目标工作表，并指定悬停标记传递的维度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["工具提示内部可视化项", "插入工作表", "所有字段"]
sources:
  - title: "Tableau · 在工具提示中创建视图（工具提示内部可视化项）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viz_in_tooltip.htm"
  - title: "Tableau · 控制标记的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties.htm"
---

# 工具提示中的可视化及其尺寸与筛选字段

工具提示内部可视化项呈现另一工作表的筛选结果图像，可在不占仪表板空间的情况下补充明细。

1. 按所需粒度创建目标工作表。在源工作表打开**标记 → 工具提示 → 插入 → 工作表**，选择目标表。

2. 保留自动生成的工作表标记。在其中编辑 `maxwidth` 和 `maxheight` 改变默认的 300 × 300 像素上限。为小窗口调整目标表的适合方式。

![悬停 · 筛选字段 · 目标工作表](./assets/controls.svg)

3. 默认**所有字段**按标记最细粒度传递适用的视图维度。仅放在**筛选器**上的字段不提供标记级键。

4. 同源工作表可在 `filter` 内用**插入**只传父级维度。同一父级下各子标记会显示相同的分解结果。跨数据源时用**所有字段**并匹配别名。
