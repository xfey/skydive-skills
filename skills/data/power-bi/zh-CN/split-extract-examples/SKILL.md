---
name: power-bi-split-extract-examples
title: "拆分列、提取文本与从示例添加列"
description: "按分隔符生成多列、多行或一个派生值。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "拆分列", "提取", "从示例添加列"]
sources:
  - title: "通过分隔符拆分列 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/split-columns-delimiter"
  - title: "在 Power BI Desktop 中添加示例中的列 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-add-column-from-example"
  - title: "Power BI Desktop 中的查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-query-overview"
---

# 拆分列、提取文本与从示例添加列

先确定输出形状。拆成多行时，其他字段会随行重复。

1. 在 Power Query 编辑器选择文本列 → **转换 → 拆分列 → 按分隔符**。输入分隔符，选择最左、最右或每次出现的位置。

2. 在**高级**选项中，固定段数拆成**列**，长度不一的列表拆成**行**。去掉结果两端空格。

![输入  AB-12-X](./assets/controls.svg)

3. 选**添加列 → 提取 → 分隔符前的文本**保留原列。在**转换**选项卡执行同类操作会改写原列。

4. 组合规则可先选输入列，再用**添加列 → 从示例**，分别输入短串和长串应得到的结果。

5. 接受前查看建议的转换。增加一个前缀更长的示例，即可区分固定字符数与按分隔符提取。
