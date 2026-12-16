---
name: excel-advanced-filter-extract
title: "高级筛选：与或条件区域及不重复记录提取"
description: "用重复表头限定区间，按行组合与或条件，将不重复结果复制到其他区域。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [高级筛选, 不重复记录, 与或条件, 条件区域]
sources:
  - title: "使用高级条件筛选 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/filter-by-using-advanced-criteria"
  - title: "筛选唯一值或删除重复值 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/filter-for-unique-values-or-remove-duplicate-values"
  - title: "Advanced Filter in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/advanced-filter.html"
---

# 高级筛选：与或条件区域及不重复记录提取

**高级筛选** 将同一行的条件按“与”组合，不同行按“或”组合。示例 A1:C500 依次为编号、组别、金额，首行为表头。条件区域与列表分开。

1. 将表头复制到 E1:G1，依次为 **组别、金额、金额**。重复金额表头方便同一行判断两个界限。

2. E2:G2 填甲、`>=100`、`<500`。E3:F3 填乙、`>=800`，G3 留空。
3. 选 `数据 > 高级 > 将筛选结果复制到其他位置`。**列表区域** 填 `$A$1:$C$500`，**条件区域** 填 `$E$1:$G$3`，**复制到** 填 `$I$1`。

![E1:G3 满足任一行条件即可](./assets/advanced-filter-extract.svg)

4. 点 **确定**。甲组要求 100 ≤ 金额 < 500，乙组要求金额 ≥ 800。条件区域不要包含整行空白，否则全部记录都会通过。

5. 要提取不重复编号，对 I 列结果含表头再次使用 **高级**。清空 **条件区域**，复制到 M1，勾选 **选择不重复的记录**。
