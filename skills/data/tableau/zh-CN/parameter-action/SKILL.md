---
name: tableau-parameter-action
title: "参数动作与多标记聚合"
description: "从选中标记写入单个参数值，并定义清除选择后的行为。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["更改参数", "源字段", "聚合"]
sources:
  - title: "Tableau · 参数动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_parameters.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
  - title: "Tableau · 添加参考线、参考区间、参考分布和参考箱"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/reference_lines.htm"
---

# 参数动作与多标记聚合

参数动作将源标记归并为单值，供所有引用该参数的对象使用。

1. 创建指定类型的目标参数并用于计算或参考线。若标记尚未提供源字段，将其放到**详细信息**。

2. 选择**仪表板 → 动作 → 添加动作 → 更改参数**，指定源工作表、**目标参数**与兼容的**源字段**。

![选择 · 平均值 · 清除选择](./assets/controls.svg)

3. 按**悬停**、**选择**或**菜单**运行。**聚合 → 无**时，多选不同值不会更新参数。数值多选可改用平均值等聚合。

4. 清除选择时选**保留当前值**锁定结果，或选**将值设置为**指定复位值。参数控件可显示写入的单值。
