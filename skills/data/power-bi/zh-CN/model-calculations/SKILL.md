---
name: power-bi-model-calculations
title: "度量值、计算列与计算表"
description: "按求值上下文和存储需求选择导入模型的计算方式。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["DAX", "度量值", "计算列", "计算表", "行上下文"]
sources:
  - title: "在 Power BI Desktop 中使用计算选项 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-calculations-options"
  - title: "在 Power BI Desktop 中创建计算列 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-calculated-columns"
  - title: "在 Power BI Desktop 中创建计算表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-calculated-tables"
  - title: "了解 Power BI Desktop 中的 DAX 基础知识 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "创建和使用参数以可视化 Power BI Desktop 中的变量 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-what-if"
  - title: "Power BI Desktop 中的动态 M 查询参数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# 度量值、计算列与计算表

三种对象都在公式栏输入 DAX，求值时机与结果形状不同。

1. 在**数据**窗格右键单击 `Fact` → **新建列**。`Net = Fact[Gross] - Fact[Offset]` 在行上下文中计算，每个导入行存一个值。

2. 该列可分组、排序或筛选。切片器改变参与计算的行，已存列值不会重算。

![导入模型求值时机](./assets/controls.svg)

3. 选**建模 → 新建度量值**。`Total = SUM(Fact[Net])` 在各单元格的筛选上下文中求值，受切片器和相关维度影响。

4. **新建表**接收表表达式，如 `Keys = DISTINCT(Fact[Key])`。结果表可建立关系，依赖数据刷新时重算。

5. 若无需保存中间列，可用 `Total = SUMX(Fact, Fact[Gross] - Fact[Offset])`。度量值遍历每个上下文中的可见行。
