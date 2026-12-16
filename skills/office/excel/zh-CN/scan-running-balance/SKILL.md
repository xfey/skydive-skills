---
name: excel-scan-running-balance
title: "SCAN 与 LAMBDA：逐行累计与首次越界定位"
description: "指定初值并逐行传递累计结果，用 XLOOKUP 查找首次越界的位置。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [SCAN, LAMBDA, 累计值, 阈值]
sources:
  - title: "SCAN 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/scan-function"
  - title: "Excel SCAN function | Exceljet"
    url: "https://exceljet.net/functions/scan-function"
---

# SCAN 与 LAMBDA：逐行累计与首次越界定位

SCAN 为每个输入返回一个结果。LAMBDA 的两个参数依次为累计值和当前项。示例表格 **数据集** 包含日期、序号和变化量。

1. 选 `数据 > 排序`，日期升序。点 **添加条件**，序号升序，确定同一天的记录次序。

2. F1 填初值 100。在表格外与首条记录平齐的 E2 输入 `=SCAN($F$1,数据集[变化量],LAMBDA(b,v,b+v))`。
3. 首项结果为初值加第一项变化量。将 `b+v` 改为 `MAX(b,v)` 可逐项求最大值。若只需最后一个累计结果，可用 REDUCE。

![首个负累计值决定查找位置](./assets/scan-running-balance.svg)

4. G2 输入 `=XLOOKUP(TRUE,E2#<0,数据集[日期],"未匹配")`。按 Cmd+1（Windows 用 Ctrl+1）将 G2 设为日期格式。

5. 用 `=MIN(F1,E2#)` 求包含初值的最小值。工作表筛选隐藏的记录仍参与 SCAN 运算。
