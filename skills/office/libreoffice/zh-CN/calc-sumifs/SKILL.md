---
name: libreoffice-calc-sumifs
title: "SUMIFS 多条件与区间边界"
description: "对齐多组范围并拼接随单元格变化的比较条件。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "SUMIFS", "多条件", "日期范围"]
sources:
  - title: "SUMIFS 函数"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/func_sumifs.html"
  - title: "地址和引用，绝对和相对"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/relativ_absolut_ref.html"
---

# SUMIFS 多条件与区间边界

在`插入 > 函数`中选择 `SUMIFS`。第一项为求和范围，其后成对指定条件范围和条件。

1. `=SUMIFS(C2:C99;A2:A99;E2;B2:B99;">0")` 仅累加 A 等于 E2 且 B 为正数的行中对应的 C 值。

2. 各范围大小必须相同，并从对应行开始。向下填充前锁定固定的源地址。

![条件一 · 条件二 · 求和](./assets/calc-sumifs.svg)

3. 用 `">="&F2` 拼出比较条件。上限不含边界时，对同一范围再加 `"<"&G2`。

4. 时间戳可用次日零点作为不含端点的上限，覆盖末日全天。
