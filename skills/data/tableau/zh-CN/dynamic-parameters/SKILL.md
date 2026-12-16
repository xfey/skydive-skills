---
name: tableau-dynamic-parameters
title: "参数值域与动态初始值"
description: "设置单个参数的类型、动态列表或范围，以及与视图无关的打开时默认值。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["创建参数", "当前值", "动态参数"]
sources:
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
  - title: "Tableau · 详细级别表达式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_lod.htm"
  - title: "Tableau · 示例 – 使用参数交换度量"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_swap.htm"
---

# 参数值域与动态初始值

参数在整个工作簿中保存单个值。只有引用它的计算、筛选器或参考线等才会随控件改变。

1. 从**数据**窗格菜单选**创建参数**，指定数据类型与**当前值**。**允许的值**选**全部**接受符合类型的输入，选**列表**限定候选值。

2. 数值或日期选**范围**时指定上下限与步长。用**显示参数**提供与值域匹配的滑块、输入框或列表。

![列表 · 范围 · 工作簿打开时](./assets/controls.svg)

3. 在**工作簿打开时**指定返回单个兼容值的字段，如日期参数可用 `{ FIXED : MAX([Date]) }`。初始计算必须独立于视图。

4. 列表另选**工作簿打开时**并指定源字段。重新打开工作簿或刷新数据源会重新查询动态值，初始值应落在更新后的值域内。
