---
name: excel-structured-table-totals
title: "Excel 表格：结构化引用、计算列与筛选汇总"
description: "用当前行引用自动填充计算列，对比 SUBTOTAL 参数 9 和 109 对隐藏行的处理。"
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

# Excel 表格：结构化引用、计算列与筛选汇总

结构化引用随表格自动扩展。A1:D1 依次为 **组别、系数、权重、结果**，结果列留空供计算列填充。

1. 选中包含 D 列的数据区域，按 **Cmd+T**（Windows **Ctrl+T**）或选 `插入 > 表格`。勾选 **表包含标题**。在 **表设计** 选项卡（Mac 部分版本为 **表格**）中将 **表名称** 改为 `DataSet`。
2. 在结果列首个数据单元格输入 `=ROUND([@系数]*[@权重],2)`。`@` 代表当前行。Excel 会填充整列，在末行最后一格按 **Tab** 新增行时沿用公式。

![计算列将当前行引用扩展到新增行](./assets/column.svg)

3. 在表格的设计选项中勾选 **汇总行**。点结果汇总单元格的下拉箭头，选 **求和**，得到 `=SUBTOTAL(109,[结果])`。参数 **109** 会跳过筛选掉的行和手动隐藏的行。
4. 在表格外的 **G2** 输入 `=SUM(DataSet[结果])`。列引用不含标题和汇总行。**G3** 输入 `=IFERROR(SUBTOTAL(109,DataSet[结果])/G2,0)`，设为 **百分比**。
5. 组别筛选为甲。显示 60、90，筛掉 50 时，G3 为 75%。参数 `9` 计入手动隐藏行，`109` 排除手动隐藏行，两者都忽略被筛掉的行。

![筛选改变 SUBTOTAL，SUM 仍计算全部行](./assets/filter.svg)
