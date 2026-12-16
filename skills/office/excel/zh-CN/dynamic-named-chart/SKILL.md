---
name: excel-dynamic-named-chart
title: "动态图表：用 INDEX 定义可扩展的系列与轴标签"
description: "用同一行数计算两个名称的引用终点，使系列值和分类轴标签同步扩展。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [定义名称, INDEX, 动态图表, COUNTA]
sources:
  - title: "公式中的名称 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/names-in-formulas"
  - title: "INDEX 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/index-function"
  - title: "为图表选择数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/select-data-for-a-chart"
  - title: "Excel 定义动态名称教程 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-dynamic-name/"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# 动态图表：用 INDEX 定义可扩展的系列与轴标签

名称引用区域可用 INDEX 指定末端单元格。示例文件 **Trend.xlsx** 的 **Log** 表中，A 列为连续分类标签，B 列为数值。首行放标题，A2:A1000 内不放合计。

1. 选 `公式 > 定义名称`，范围选工作簿，名称填 **MonthsAxis**。**引用位置** 填 `=Log!$A$2:INDEX(Log!$A$2:$A$1000,COUNTA(Log!$A$2:$A$1000))`。 Mac 可按 **Cmd+F3** 直接打开 **定义名称**。

2. 再定义 **SeriesValues** 为 `=Log!$B$2:INDEX(Log!$B$2:$B$1000,COUNTA(Log!$A$2:$A$1000))`。均按 A 列计数，某月数值缺失时仍能对齐。
3. 选现有数据，点 `插入 > 插入折线图或面积图 > 折线图`，再选 `图表设计 > 选择数据`。编辑数值系列，将系列值换成 `=Trend.xlsx!SeriesValues`。

![新增分类时两个名称同步延伸](./assets/dynamic-named-chart.svg)

4. 在 **水平(分类)轴标签** 下编辑区域，填 `=Trend.xlsx!MonthsAxis`。Mac 在 **选择数据源** 的分类轴标签框填入。

5. 在末行下方追加一组标签和数值。COUNTA 会统计返回空文本的公式，未用的标签格应保持空白。扩容时同时调整两个名称中的 1000 行上限。
