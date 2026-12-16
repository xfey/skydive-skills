---
name: tableau-lod-denominator
title: "固定分母与重复的详细级别结果"
description: "让标记与固定总体比较，避免重复计入更粗粒度的结果。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["总额百分比", "FIXED", "上下文", "复制"]
sources:
  - title: "Tableau · 筛选器和详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · 使详细级别表达式与视图详细级别一致"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_replication.htm"
  - title: "Tableau · Tableau 的操作顺序"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/order_of_operations.htm"
  - title: "Tableau · 计算入门指南"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_create.htm"
---

# 固定分母与重复的详细级别结果

全表范围的 FIXED 表达式可在普通维度筛选时保持分母不变。

1. 用**分析 → 创建计算字段**，将 `{ FIXED : SUM([Value]) }` 命名为 `[Base]`。省略维度表示整个总体只有一个结果。

2. 创建 `IF MIN([Base]) <> 0 THEN SUM([Value])/MIN([Base]) END`。最小值在每个标记内只取一次重复的常量。

![全部成员 · 维度筛选器 · 上下文筛选器](./assets/controls.svg)

3. 比率放到**标签**，格式设为**百分比**。筛选普通维度后，剩余标签相加可能不足 100%。

4. 选**添加到上下文**可按子集重算基数。若要计算可见标记间的占比，选**快速表计算 → 总额百分比**并指定分区。
