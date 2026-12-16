---
name: libreoffice-calc-advanced-filter
title: "高级筛选条件区域"
description: "用独立单元格区域表达多组与、或条件。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "高级筛选", "条件区域", "与或逻辑"]
sources:
  - title: "Applying Advanced Filters"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/specialfilter.html"
  - title: "高级筛选"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12040300.html"
  - title: "选项"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12040201.html"
---

# 高级筛选条件区域

将相关源列标题复制到空白处。条件区域中的标签必须与源标题一致。

1. 同行各条件需要同时满足。某字段留空表示本行对它不作限制。

2. 不同组合分行填写。同一字段要限定上下界时，在两列重复相同标题。

![条件行一 · 条件行二 · 结果](./assets/calc-advanced-filter.svg)

3. 选中原数据，选择`数据 > 更多筛选 > 高级筛选`，指定含标题的条件区域。

4. 条件区域不要包含空白条件行，否则无限制的一行可能匹配全部记录。可指定复制位置另存结果。
