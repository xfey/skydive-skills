---
name: excel-what-if-data-tables
title: "模拟运算表：单变量与双变量敏感性分析"
description: "区分行输入与列输入，指定模型变量和输出公式，生成敏感性矩阵。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [模拟分析, 模拟运算表, 敏感性分析, 双变量]
sources:
  - title: "使用模拟运算表计算多个结果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/calculate-multiple-results-by-using-a-data-table"
  - title: "使用 Excel for Mac 中的数据表计算多个结果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/calculate-multiple-results-by-using-a-data-table-in-excel-for-mac"
  - title: "Data Tables in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/data-tables.html"
---

# 模拟运算表：单变量与双变量敏感性分析

模拟运算表将标题值依次代入同一工作表中的输入单元格。示例在 B2:B4 依次填 30、100、18，B5 输入 `=(B2-B4)*B3-500`。

1. 单变量试算时 D2 留空，D3:D5 依次填 80、100、120，E2 输入 `=B5`。选中 D2:E5。

2. 选 `数据 > 模拟分析 > 模拟运算表`。**输入引用行的单元格** 留空，**输入引用列的单元格** 选 B3，确定。E4 应为 700。
3. 双变量时，左上角 G2 输入 `=B5` 引用输出公式，H2:J2 横填 28、30、32，G3:G5 竖填 80、100、120。

![模拟运算表的行列参数对应关系](./assets/table.svg)

4. 选 G2:J5，重新打开 **模拟运算表**。**输入引用行的单元格** 选 B2，对应顶行。**输入引用列的单元格** 选 B3，对应首列。

5. 改行列标题即可试算新值。要重建时一次清空整个 H3:J5，结果区属于同一个数组。

![顶行代入 B2，首列代入 B3](./assets/what-if-data-tables.svg)
