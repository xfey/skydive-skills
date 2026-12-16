---
name: power-bi-query-dependencies
title: "引用、复制与查询加载设置"
description: "建立查询分支，控制哪些结果进入语义模型。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "引用", "复制", "启用加载"]
sources:
  - title: "使用“查询”窗格 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/queries-pane"
  - title: "Power Query 查询参考 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/power-query-referenced-queries"
  - title: "在 Power BI 中管理查询刷新 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/refresh-include-in-report-refresh"
---

# 引用、复制与查询加载设置

即使上游结果没有加载为模型表，下游查询仍可复用它的处理步骤。

1. 在 Power Query 编辑器右键单击查询 → **引用**。首步指向原查询的结果，上游更改会传递到此分支。

2. 选**复制**得到现有步骤的独立副本。复制的 M 代码内部已有的引用仍指向原目标。

![更改上游筛选条件](./assets/controls.svg)

3. 在中间查询上取消**启用加载**，最终分支保持启用。已有表关闭加载后，应用更改会移除该表。

4. **包括在报表刷新中**控制已加载查询是否参与刷新。取消后仍保留此前加载的表。

5. 引用共享处理逻辑。即便上游用了 `Table.Buffer`，两个加载分支仍可能各自请求数据源。
