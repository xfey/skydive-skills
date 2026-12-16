---
name: power-bi-merge-append
title: "合并查询的联接类型、模糊键与追加查询"
description: "按键匹配行，或按列名纵向堆叠表。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "合并查询", "模糊匹配", "追加查询"]
sources:
  - title: "合并查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/merge-queries-overview"
  - title: "模糊合并 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/merge-queries-fuzzy-match"
  - title: "追加查询 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/append-queries"
  - title: "在 Power BI Desktop 中调整和合并数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-shape-and-combine-data"
---

# 合并查询的联接类型、模糊键与追加查询

合并为匹配记录生成嵌套表，追加直接增加行，无需匹配键。

1. 在 Power Query 编辑器选**开始 → 合并查询**。在两侧预览中选同类型的对应列。复合键用 `Ctrl` 按相同次序多选。

2. **内部联接**只保留匹配项。**左外部联接**或**右外部联接**保留指定侧全部行，**完全外部联接**保留两侧。**左反联接**和**右反联接**只找指定侧的未匹配行。

![展开后保留的键](./assets/controls.svg)

3. 展开结果列并选择字段。右侧一个键匹配多行时，展开会复制相应左行。

4. 文本键可启用**使用模糊匹配执行合并**。将**相似性阈值**从 0.80 向 1 调高可收紧匹配，将**匹配数**设为 1 只取一个候选项。

5. 粒度相同的输入可用**开始 → 追加查询**。列顺序可不同，缺列补 `null`。
