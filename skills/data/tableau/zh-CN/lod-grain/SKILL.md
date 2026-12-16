---
name: tableau-lod-grain
title: "FIXED、INCLUDE 与 EXCLUDE 的粒度"
description: "独立声明计算粒度，或相对当前视图添加、移除维度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["LOD", "详细级别", "FIXED", "INCLUDE", "EXCLUDE"]
sources:
  - title: "Tableau · 详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod.htm"
  - title: "Tableau · FIXED 详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_fixed.htm"
  - title: "Tableau · INCLUDE 详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_include.htm"
  - title: "Tableau · EXCLUDE 详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_exclude.htm"
  - title: "Tableau · 筛选器和详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · 使用上下文筛选器改善性能"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_context.htm"
---

# FIXED、INCLUDE 与 EXCLUDE 的粒度

视图按 `[Group]` 和 `[Period]` 分组时，大括号中的维度声明决定内部聚合的粒度。

1. 用**分析 → 创建计算字段**。`{ FIXED [Group] : SUM([Value]) }` 按组计算总量，即使各标记的时段不同，同组结果也相同。

2. `{ INCLUDE [Key] : SUM([Value]) }` 在组和时段之下增加键。胶囊设为**平均值**，对每个可见单元格内各键的合计求平均。

![FIXED · INCLUDE · EXCLUDE](./assets/controls.svg)

3. `{ EXCLUDE [Period] : SUM([Value]) }` 移除时段，保留其他视图维度。再增加维度会影响此结果，FIXED 声明的粒度仍不变。

4. 普通维度筛选在 FIXED 之后、INCLUDE 与 EXCLUDE 之前执行。要收窄 FIXED 的范围，在筛选器上选**添加到上下文**。
