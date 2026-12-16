---
name: power-bi-group-by
title: "分组依据与嵌套表输出"
description: "按指定键组合计数、总和与明细子表。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "分组依据", "所有行", "Table.Max"]
sources:
  - title: "分组或汇总行 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/group-by"
  - title: "使用 Power Query 转换数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/power-query-ui"
---

# 分组依据与嵌套表输出

分组列每种非重复组合生成一行。

1. 在 Power Query 编辑器选键列 → **开始 → 分组依据**。用**高级**模式添加其他分组列。

2. 分别命名输出。**计数行**会计入含空值的记录，**总和**需指定数值列。

![每个键一行](./assets/controls.svg)

3. 增加**所有行**操作并命名为 `Detail`，每组保留一张表。点表链接旁的空白处可在下方预览明细。

4. 用**添加列 → 自定义列**输入 `Table.Max([Detail], "Value")`，每组返回最大值所在的一条记录。

5. 展开这条记录即可带出同一行的其他字段。若展开整张子表，每条明细都会重复组总计。
