---
name: excel-gantt-stacked-bars
title: "甘特图：堆积条形图、隐藏起始系列与日期轴"
description: "用日期序列号控制偏移，反转类别顺序并设置时间轴下限。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [甘特图, 堆积条形图, 日期, 坐标轴最小值]
sources:
  - title: "在 Excel 中使用甘特图显示数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/present-your-data-in-a-gantt-chart-in-excel"
  - title: "Gantt Chart in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/gantt-chart.html"
---

# 甘特图：堆积条形图、隐藏起始系列与日期轴

堆积条形图将工期系列叠放在开始日期系列之后。隐藏起始系列仍保留日期偏移。A:D 依次为任务、开始日期、工期、结束日期，B、D 为日期值。

1. 首尾两天均计入时 C2 用 `=D2-B2+1`，不含结束日时用 `=D2-B2`。向下填充，设置为零位小数的 **数值**。

2. 选中 A:C 有数据的区域，点 `插入 > 插入柱形图或条形图 > 二维条形图 > 堆积条形图`。若任务出现在图例，点 `图表设计 > 切换行/列`。
3. 右键 **开始日期** 系列，在 `设置数据系列格式 > 填充与线条` 选 **无填充**、**无线条**，保留该系列占位。

![隐藏开始日期后只显示工期](./assets/gantt-stacked-bars.svg)

4. 右键任务轴，选 `设置坐标轴格式 > 逆序类别`，让首项任务置顶。

5. 九项任务可在空格用 `=MIN(B2:B10)` 求首日，设为 **常规** 读取序列号。将序列号填入横轴 **边界 > 最小值**，横轴数字格式设为 `m/d`。
