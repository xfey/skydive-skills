---
name: excel-reconcile-list-counts
title: "双表核对：合并唯一键与比较出现次数"
description: "合并两列键并去重，按出现次数筛出缺项和重复次数不一致的记录。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [UNIQUE, VSTACK, COUNTIF, 对账, 重复次数]
sources:
  - title: "UNIQUE 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/unique-function"
  - title: "VSTACK 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/vstack-function"
  - title: "COUNTIFS 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/countifs-function"
  - title: "Excel 使用公式提取不重复数据 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-formula-extract-unique-values/"
  - title: "动态数组公式和溢出的数组行为 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# 双表核对：合并唯一键与比较出现次数

核对两列时需统计重复键出现的次数。A2:A500 和 B2:B500 为两列字母数字编号，两边统一按文本存储。

1. D2 输入 `=LET(ids,VSTACK(A2:A500,B2:B500),SORT(UNIQUE(FILTER(ids,ids<>""))))`。下方留出空间容纳两边的编号并集。

2. E2 输入 `=COUNTIF(A2:A500,D2#)`，F2 输入 `=COUNTIF(B2:B500,D2#)`，按唯一编号分别统计次数。
3. G2 输入 `=E2#-F2#`。正数表示 A 列出现次数更多，负数表示 B 列出现次数更多。

![两边都存在的编号也要核对次数](./assets/reconcile-list-counts.svg)

4. I2 输入 `=FILTER(HSTACK(D2#,E2#,F2#,G2#),G2#<>0,"已平账")` 提取异常，I:L 留空供结果溢出。

5. 差额为零表示两边次数相同。COUNTIF 不区分大小写。溢出公式只能在起始单元格编辑。若两列来自外部查询，先用 `数据 > 全部刷新` 更新输入。
