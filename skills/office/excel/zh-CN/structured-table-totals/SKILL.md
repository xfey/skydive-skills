---
name: excel-structured-table-totals
title: "用结构化引用自动填充订单金额并计算筛选占比"
description: "用表格计算列逐行算金额，再用汇总行和 SUBTOTAL 对照可见金额与全部订单总额。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [Excel 表格, 结构化引用, 计算列, 汇总行, SUBTOTAL, 筛选占比]
sources:
  - title: "对 Excel 表格使用结构化引用 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/using-structured-references-with-excel-tables"
  - title: "汇总 Excel 表格中的数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/total-the-data-in-an-excel-table"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "Excel Tables | Exceljet"
    url: "https://exceljet.net/articles/excel-tables"
---

# 用结构化引用自动填充订单金额并计算筛选占比

A1:D1 依次填 **地区、数量、单价、金额**。在 A:C 输入订单，金额列先留空。

1. 选中包含 D 列的订单区域，按 **Cmd+T**（Windows **Ctrl+T**）或选 `插入 > 表格`。勾选 **表包含标题**。在 **表设计** 选项卡（Mac 部分版本为 **表格**）中将 **表名称** 改为 `Orders`。
2. 在首个金额单元格输入 `=ROUND([@数量]*[@单价],2)`，公式自动填满计算列。`@` 代表当前行。在末行最后一个单元格按 **Tab**，新增订单行会沿用公式。

![表格扩展时，每行金额都引用本行的数量和单价](./assets/column.svg)

3. 在表格的设计选项中勾选 **汇总行**。点金额汇总单元格的下拉箭头，选 **求和**，得到 `=SUBTOTAL(109,[金额])`。参数 **109** 会跳过筛选掉的行和手动隐藏的行。
4. 在表格外的 **G2** 输入 `=SUM(Orders[金额])`。列引用不含标题和汇总行。**G3** 输入 `=IFERROR(SUBTOTAL(109,Orders[金额])/G2,0)`，设为 **百分比**。
5. 将 **地区** 筛选为 **华东**。若显示 60 和 90、隐藏 50，汇总行为 **150**，G2 仍为 **200**，G3 显示 **75%**。

![筛选华东后，可见金额和占比变化，全部订单金额仍为 200](./assets/filter.svg)
