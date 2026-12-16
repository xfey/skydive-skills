---
name: word-table-formulas
title: "表格公式、位置参数与域更新"
description: "用方向参数或单元格地址计算，在输入变化后更新公式域。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["公式", "上方求和", "单元格引用", "数字格式"]
sources:
  - title: "在 Word 表格中使用公式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/use-a-formula-in-a-word-table"
  - title: "Using Tables for Organizing and Formatting in Microsoft Word"
    url: "https://www.addbalance.com/usersguide/tables.htm"
---

# 表格公式、位置参数与域更新

Word 表格公式属于域，插入或更新时才计算。修改数据后可能暂时显示旧结果。

1. 点入空的结果单元格，选`表格布局 > 公式`（Mac 也可选`表格 > 公式`）。若默认方向不对，改写建议的公式。

2. `=SUM(ABOVE)` 汇总上方，`=SUM(LEFT)` 汇总左侧。方向引用范围中空的数值格可填 0，以免取数提前中断。

![B2 为 4、B3 为 6 时的公式域](./assets/table-formulas.svg)

3. 固定范围用 `=SUM(B2:B4)` 或 `=PRODUCT(B2,C2)`。列从 A、行从 1 开始，标题行也计入。**数字格式**可选 `#,##0.00`。

4. 选中结果按 `Shift+F9` 查看域代码，选整表按 `F9` 重算。插入或删除行后重新核对显式单元格地址。
