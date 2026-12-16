---
name: excel-groupby-pivotby-sales
title: "GROUPBY 与 PIVOTBY：动态分组汇总与交叉表"
description: "控制标题、排序方向、筛选数组和总计层级，生成自动重算的汇总区域。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [GROUPBY, PIVOTBY, 动态数组, 交叉汇总]
sources:
  - title: "GROUPBY 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/groupby-function"
  - title: "PIVOTBY 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/pivotby-function"
  - title: "Excel GROUPBY function | Exceljet"
    url: "https://exceljet.net/functions/groupby-function"
  - title: "动态数组公式和溢出的数组行为 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# GROUPBY 与 PIVOTBY：动态分组汇总与交叉表

GROUPBY 按行分组，PIVOTBY 还能增加列维度。两者都随输入变化重算。Microsoft 365 示例表格 **数据集** 含组别、类型、金额三列。

1. 选中源区域，点 `插入 > 表格`。在 **表设计**（Mac 部分版本为 **表格**）中将表名称设为 **数据集**。表格外 E1:F1 填组别、汇总值。

2. E2 输入 `=GROUPBY(数据集[组别],数据集[金额],SUM,0,0,-2)`。两个 0 分别表示输入不含标题、不生成总计，`-2` 表示按结果第二列降序排列。
3. 需要条件汇总时，在 `-2` 后加入第七个参数 `数据集[类型]="X"`。筛选数组应为每行源数据提供一个逻辑值。

![两种分组函数的行合计一致](./assets/groupby-pivotby-sales.svg)

4. H2 输入 `=PIVOTBY(数据集[组别],数据集[类型],数据集[金额],SUM,0,1,,1)`。两个 1 分别启用行、列方向的总计。

5. PIVOTBY 第七个参数留空时使用默认行排序。新增类型会向右扩展结果。出现 `#SPILL!` 时清空挡住溢出的单元格。
