---
name: gws-arrayformula
title: "ARRAYFORMULA 与数组展开"
description: "对齐输入范围，用一条公式计算整列并排除数组展开障碍。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "ARRAYFORMULA", "数组展开"]
sources:
  - title: "ARRAYFORMULA"
    url: "https://support.google.com/docs/answer/3093275?hl=zh-Hans"
---

# ARRAYFORMULA 与数组展开

**Google 表格 → C2 → 公式栏**

- A 列为数量，B 列为单价，在 C2 输入一次 `=ARRAYFORMULA(A2:A100*B2:B100)`。第 2 行计算 A2 乘 B2，第 100 行使用 A100 和 B100。

- 若存在空行，改用 `=ARRAYFORMULA(IF(A2:A100="","",A2:A100*B2:B100))`，A 列为空时就不会显示零。

- 两个输入范围的起止行应一致。使用 `A2:A` 这样的开放范围时，输出位置也会一直占到工作表末行。

![行号 / A / B / C = A × B · 2 / 3 / 4 / 12 · 3 / 5 / 2 / 10 · 4 / — / 7 / ""](./assets/diagram.svg)

- 只有 C2 保存公式。结果为 `""` 的单元格虽然看似空白，仍被数组占用。修改计算规则应编辑 C2。

- 若出现 `#REF!`，查看覆盖提示。将 C3:C100 中的原值移开，或取消输出区的单元格合并。

- `FILTER`、`SORT` 和 `UNIQUE` 本身就可展开数组。仅用 ARRAYFORMULA 包住 `SUM` 仍只会得到一个汇总值。
