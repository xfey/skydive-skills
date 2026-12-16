---
name: tableau-calculation-grain
title: "行级公式、聚合比率与 ATTR"
description: "控制除法与空值处理的计算阶段，并识别一个标记中存在多个维度值的情况。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["计算字段", "ATTR", "IFNULL", "ZN"]
sources:
  - title: "Tableau · 计算入门指南"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_create.htm"
  - title: "Tableau · 聚合函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_aggregate_create.htm"
  - title: "Tableau · 逻辑函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_logical.htm"
  - title: "Tableau · Tableau 中的数据聚合"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_aggregation.htm"
---

# 行级公式、聚合比率与 ATTR

行级公式在视图分组前计算，聚合公式按标记粒度计算。

1. 打开**分析 → 创建计算字段**。用 `IF [B] <> 0 THEN [A]/[B] END` 求逐行比率，在胶囊上选**平均值**使有效行等权。

2. 总量之比用 `IF SUM([B]) <> 0 THEN SUM([A])/SUM([B]) END`。胶囊显示 `AGG`，运算两侧的聚合级别须兼容。

![原始行 · 比率平均值 · 总量之比](./assets/controls.svg)

3. 用 `ATTR([Key])` 取标记内唯一的非 Null 值。星号表示有多个值，可将键放到**详细信息**拆分。

4. `IFNULL([A],[B])` 提供替代值。`AVG(ZN([A]))` 将空值按零计入平均，`ZN(AVG([A]))` 先忽略空值求平均，再替换为空的结果。
