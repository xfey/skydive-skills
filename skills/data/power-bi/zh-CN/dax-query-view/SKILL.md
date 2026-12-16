---
name: power-bi-dax-query-view
title: "DAX 查询视图与查询范围度量值"
description: "运行表表达式，将选定的度量值定义写入可编辑模型。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["DAX 查询视图", "EVALUATE", "DEFINE MEASURE", "快速查询"]
sources:
  - title: "使用 DAX 查询视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/dax-query-view"
  - title: "使用性能分析器检查报表性能 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/performance-analyzer"
---

# DAX 查询视图与查询范围度量值

查询返回结果网格，单独运行不会改写模型定义。

1. 从左侧进入 **DAX 查询视图**。在**数据**中右键单击度量值 → **快速查询 → 定义和评估**，生成并运行可编辑查询。

2. 表结果可用 `EVALUATE TOPN(10, VALUES(Fact[Key]), Fact[Key], ASC)`。标量需包装成表，如 `EVALUATE { COUNTROWS(Fact) }`。

![查询范围与持久化](./assets/controls.svg)

3. 试用 `DEFINE MEASURE Fact[N] = COUNTROWS(Fact) EVALUATE { [N] }`。本次查询中局部定义优先于模型同名度量值。

4. **运行**执行选中内容或整个脚本。选取依赖局部定义的行时要包含 `DEFINE` 块。`Ctrl+Alt+P` 打开命令面板。

5. 用单个定义上方的**更新模型**写入该项，或用**通过更改更新模型**批量写入。实时连接会限制模型编辑。
