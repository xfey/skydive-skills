---
name: numbers-pivot-charts
title: "根据合计与值字段创建透视图表"
description: "绘制指定汇总层级，并在透视布局改变后重新指定图表数据。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["透视图表", "总计", "编辑数据引用"]
sources:
  - title: "在 Mac 上的 Numbers 表格中选择数据以创建图表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan1c3c6123b/mac"
  - title: "在 Mac 上的 Numbers 表格中修改图表数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan72719392/mac"
  - title: "在 Mac 上的 Numbers 表格中刷新数据透视表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanaac8c7972/mac"
---

# 根据合计与值字段创建透视图表

绘制指定汇总层级，并在透视布局改变后重新指定图表数据。

1. 选择要绘制的层级中有值的透视单元格。**合计**单元格对应群组结果，**总计**对应整体汇总。

2. 点按工具栏中的**图表**，选取**二维图表**、**三维图表**或**交互式**，再点按图表样式。

3. 选中图表并点按**编辑数据引用**。点按任意列的圆点，选取要绘制的列、行或值数据。

![数据透视表 → 行 · 值 → 合计 · 所选区域 → 合计单元格 → 序列 · 图表 → 刷新 → 关联数据](./assets/diagram.svg)

4. 调整引用后点按**完成**。若明细与合计同时出现，重新选择目标汇总层级，以免重复统计。

5. 原始记录变化后，选择数据透视表并点按`整理 > 透视选项 > 刷新`。关联图表会跟随刷新的透视值更新。
