---
name: excel-scenario-comparison
title: "方案管理器：可变单元格与方案摘要"
description: "保存多组输入值，切换活动方案并在静态摘要中比较结果单元格。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [windows]
tags: [方案管理器, 模拟分析, 方案摘要]
sources:
  - title: "使用方案在各种值集之间切换 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/switch-between-various-sets-of-values-by-using-scenarios"
  - title: "What-If Analysis in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/data-analysis/what-if-analysis.html"
---

# 方案管理器：可变单元格与方案摘要

Windows 版每个方案最多保存 32 个可变单元格。结果单元格存放依赖公式。示例中 B2:B4 依次为 30、18、100，B5 为 `=(B2-B3)*B4-500`。

1. 用 **名称框** 分别给 B2 到 B5 命名为 **输入甲、输入乙、输入丙、输出值**，方便在摘要中识别。

2. 选中 B2:B4，点 `数据 > 模拟分析 > 方案管理器 > 添加`。命名为 **基准**，保留当前数值。
3. 用相同的 **可变单元格** 添加 **方案甲**（28、19、80）和 **方案乙**（32、18、120）。按地址顺序输入数值。

![三个输入值一起切换](./assets/scenario-comparison.svg)

4. 选中某方案，点 **显示**，将假设写入 B2:B4。制表前重新显示基准方案。

5. 点 **摘要**，选 **方案摘要**，**结果单元格** 选 B5。修改方案后需重新生成摘要，原报表保留创建时的数值。
