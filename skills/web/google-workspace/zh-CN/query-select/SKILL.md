---
name: gws-query-select
title: "QUERY 选列、条件与排序"
description: "用查询重排列顺序、按类型筛选并重命名结果列，保留源数据布局。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "QUERY", "选列", "条件", "排序"]
sources:
  - title: "QUERY"
    url: "https://support.google.com/docs/answer/3093343?hl=zh-Hans"
---

# QUERY 选列、条件与排序

**Google 表格 → A1:C100 以外的空白单元格 → 公式栏**

- 输入 `=QUERY(A1:C100,"select B, A where C >= 10 order by C desc label B 'Item'",1)`。假设 A 为日期，B 为文本，C 为数值。如果所在地区用分号分隔参数，只替换引号外的分隔符。

- 末尾 `1` 表示源区域有一行标题。无标题用 `0`，省略或用 `-1` 时由表格推断。

- `select B, A` 只输出两列，C 参与筛选与排序。普通区域可用列字母，数组输入可用 `Col1`、`Col2`。

![B / C / C ≥ 10 / 名次 · A / 8 / — / — · B / 12 / ✓ / 2 · C / 25 / ✓ / 1](./assets/diagram.svg)

- 双引号内的查询文本中，用 `where B = 'Open'` 比较文本，用 `where A >= date '2025-01-01'` 比较日期。非空判断用 `is not null`。

- `order by C desc` 按数值降序排列。`label B 'Item'` 只改显示标题。也可用 E1 中的完整查询字符串替换第二个参数。

- QUERY 使用类似 SQL 的 Google 可视化查询语言。列类型由多数值决定，混入数值列的文本可能被当作空值。
