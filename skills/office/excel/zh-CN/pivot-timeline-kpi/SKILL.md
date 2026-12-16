---
name: excel-pivot-timeline-kpi
title: "数据透视表：日程表筛选与 GETPIVOTDATA 取值"
description: "用日程表筛选连续日期区间，按字段名和项目名提取可见汇总值。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 日程表, GETPIVOTDATA, 看板]
sources:
  - title: "创建数据透视表日程表以筛选日期 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-pivottable-timeline-to-filter-dates"
  - title: "GETPIVOTDATA 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/getpivotdata-function"
  - title: "GETPIVOTDATA function in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/getpivotdata.html"
---

# 数据透视表：日程表筛选与 GETPIVOTDATA 取值

日程表按日期筛选，GETPIVOTDATA 按字段和项目读取筛选后的汇总值。用 `插入 > 数据透视表` 在 A3 建表。源字段为日期、组别、金额，组别放 **行**，金额在 **值** 中求和。

1. 单击透视表，选 `数据透视表分析 > 插入日程表`，勾选日期并确定。

2. 将时间级别切换为 **月**，从一月拖到三月。拖动任意一端的控点可改变区间。
3. H2 填 **甲**。在 H3 输入 `=`，单击甲组汇总值后回车。若只得到地址，启用 `数据透视表分析 > 选项 ▾ > 生成 GetPivotData`，也可直接输入公式。

![H3 只汇总选中的月份](./assets/timeline.svg)

4. 将公式中的项目名换成 H2，如 `=GETPIVOTDATA("金额",$A$3,"组别",H2)`。保留 Excel 生成的字段名，锚点须在透视表内。

5. 项目被完全筛掉时可能返回 `#REF!`。点日程表的 **清除筛选器**，区分项目不可见和字段名或锚点错误。

![GETPIVOTDATA 汇总值随日期选区变化](./assets/pivot-timeline-kpi.svg)
