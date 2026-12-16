---
name: wps-office-sheets-data-table
title: "单变量与双变量模拟运算表"
description: "将行列试算值映射回输入格，读取交点结果。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "模拟运算表", "行输入", "列输入", "交点"]
sources:
  - title: "WPS表格模拟运算表功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459974515740674"
  - title: "WPS表格计算选项功能使用指南"
    url: "https://help.wps.cn/c/et-gsyhs/2104459972036907009"
---

# 单变量与双变量模拟运算表

在表格中为 `数据 > 模拟分析 > 模拟运算表` 准备试算区域。设 C1 为 `=A1*B1`，A1、B1 存数值。

1. 双变量时 E3 填 `=C1`，F3:G3 横排 2、4，E4:E5 竖排 5、6。连同空白结果格选中 E3:G5。

2. 打开模拟运算表，将 **输入引用行的单元格** 设为 A1，对应横排值。**输入引用列的单元格** 设为 B1，对应竖排值。

![行输入 · 列输入 · 交点](./assets/sheets-data-table.svg)

3. F4 计算 2 × 5，G5 计算 4 × 6。修改一个试算值会影响对应行或列的结果。

4. 仅竖排单变量时，把结果引用放在首个试算值右上方一格，行输入留空，只设列输入。
