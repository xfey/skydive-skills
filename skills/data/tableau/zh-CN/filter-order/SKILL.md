---
name: tableau-filter-order
title: "操作顺序与上下文筛选器"
description: "判断筛选器改变的是排名范围、详细级别表达式的分母，还是最终显示的标记。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["操作顺序", "上下文", "FIXED", "前 N 个", "表计算"]
sources:
  - title: "Tableau · Tableau 的操作顺序"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/order_of_operations.htm"
  - title: "Tableau · 筛选器和详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · 使用上下文筛选器改善性能"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_context.htm"
  - title: "Tableau · 筛选数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering.htm"
---

# 操作顺序与上下文筛选器

**筛选器**功能区中胶囊的排列不决定执行顺序。下图按从上到下的顺序执行。

1. 数据提取筛选器限定存储行，数据源筛选器限定可用数据。右键单击**筛选器**中的维度，选**添加到上下文**建立工作表子集，胶囊变灰。

2. 普通维度筛选与前 N 个结果取交集，不会缩小排名候选范围，也不改变 `FIXED` 与条件集的输入。将范围维度加入上下文可在范围内取前 N 个。选**从上下文移除**可恢复原候选范围。

![数据提取 → 数据源 · 上下文 · 集 · 条件 · 前 N 个 · FIXED · 维度 · INCLUDE · EXCLUDE · 度量 · 表计算筛选器](./assets/controls.svg)

3. 普通维度筛选器会影响 `INCLUDE` 和 `EXCLUDE`。度量筛选器随后检验聚合结果，无法回头删除早先详细级别计算的输入行。

4. `INDEX() <= 10` 等表计算筛选器在计算后隐藏标记，**总额百分比**的分母仍可包含这些标记。
