---
name: gws-query-pivot
title: "QUERY 分组汇总与透视列"
description: "用 GROUP BY 合并重复键，再用 PIVOT 将类别展开成列。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "QUERY", "分组汇总", "透视"]
sources:
  - title: "QUERY"
    url: "https://support.google.com/docs/answer/3093343?hl=zh-Hans"
---

# QUERY 分组汇总与透视列

**Google 表格 → 公式栏 → QUERY(数据, 查询, 标题数)**

- 设 A 列为行键，B 列为类别，C 列为金额，第 1 行为标题。把公式放在输入范围外。

- `=QUERY(A1:C100,"select A, sum(C) where A is not null group by A order by sum(C) desc label sum(C) 'Total'",1)` 让每个键只占一行。

- 未参与聚合的选中列都要列入 `group by`。若每个类别单独占行，需同时选择 A、B 并按这两列分组。

![X · Q1 → 4 + 6 → 10 · X · Q2 → 3 → 3 · 分组总计 → 10 + 3 → 13](./assets/diagram.svg)

- `=QUERY(A1:C100,"select A, sum(C) where A is not null group by A pivot B",1)` 为 B 列的每个不同值生成一列。

- 输入 `(X,Q1,4)`、`(X,Q1,6)`、`(X,Q2,3)` 时，X 行的 Q1 为 10，Q2 为 3。没有对应记录的位置可能为空。

- `where` 放在 `group by` 前，`pivot` 放在其后。右侧预留新类别所需的列，透视后的聚合项不能同时作为排序键。
