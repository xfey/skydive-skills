---
name: gws-filter-unique-sort
title: "组合 FILTER、UNIQUE 与 SORT"
description: "生成随条件和源数据变化而伸缩的排序去重列表。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "FILTER", "UNIQUE", "SORT"]
sources:
  - title: "FILTER 函数"
    url: "https://support.google.com/docs/answer/3093197?hl=zh-Hans"
  - title: "UNIQUE 函数"
    url: "https://support.google.com/docs/answer/10522653?hl=zh-Hans"
  - title: "SORT"
    url: "https://support.google.com/docs/answer/3093150?hl=zh-Hans"
---

# 组合 FILTER、UNIQUE 与 SORT

**Google 表格 → 空白输出单元格 → 公式栏**

- A 列为名称，B 列为状态。先输入 `=FILTER(A2:A100,B2:B100="Open",A2:A100<>"")`，两项条件须同时成立。

- 每项条件与输入范围须覆盖相同行数。任一状态即可时，把 `(B2:B100="Open")+(B2:B100="Hold")` 作为一个条件。

- `UNIQUE` 保留每种不同行的首次出现项。若只按名称去重，只传入名称列，避免其他列影响判断。

![FILTER 筛选 → B · A · B · UNIQUE 去重 → B · A · SORT 升序 → A · B](./assets/diagram.svg)

- `=SORT(UNIQUE(FILTER(A2:A100,B2:B100="Open",A2:A100<>"")),1,TRUE)` 按结果第 1 列升序排列。`FALSE` 改为降序。

- `FILTER` 没有匹配时返回 `#N/A`。核对输入尺寸后，可在外层加 `IFNA(…,"")`。
