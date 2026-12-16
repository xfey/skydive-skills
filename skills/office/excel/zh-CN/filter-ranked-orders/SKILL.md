---
name: excel-filter-ranked-orders
title: "FILTER、SORTBY 与 TAKE：多条件筛选和前 N 项"
description: "组合布尔条件，设置同值时的次级排序键，限制返回行数并处理空结果。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [FILTER, SORTBY, TAKE, 前十名, 溢出区域]
sources:
  - title: "FILTER 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/filter-function"
  - title: "SORTBY 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/sortby-function"
  - title: "TAKE 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/take-function"
  - title: "Excel FILTER function | Exceljet"
    url: "https://exceljet.net/functions/filter-function"
  - title: "动态数组公式和溢出的数组行为 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# FILTER、SORTBY 与 TAKE：多条件筛选和前 N 项

Microsoft 365 中，FILTER 选行，SORTBY 对结果排序，TAKE 限制行数。表格 **数据集** 含编号、组别、状态、金额。H1 为组别条件。

1. 仅将四列表头复制到 G3:J3，清空 G4:J8 供结果溢出。

2. G4 试算 `=FILTER(数据集,(数据集[组别]=H1)*(数据集[状态]="待处理"),"无记录")`。乘号要求两项条件同时满足。
3. 将 G4 换成 `=LET(ok,(数据集[组别]=H1)*(数据集[状态]="待处理"),IF(SUM(ok)=0,"无记录",LET(x,FILTER(数据集,ok),TAKE(SORTBY(x,CHOOSECOLS(x,4),-1,CHOOSECOLS(x,1),1),5))))`。

![首个排序键相同时按第二个键升序](./assets/filter-ranked-orders.svg)

4. 没有符合项时直接返回提示，避免排序空结果。两个排序键都从筛选结果提取，行数一致。

5. 将 5 换成 `H2` 可动态控制行数。正数取首端，负数取末端，零返回 `#CALC!`。扩大结果区域前清除阻挡溢出的内容。
