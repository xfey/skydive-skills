---
name: power-bi-incremental-refresh
title: "增量刷新窗口与分区边界"
description: "绑定 RangeStart 和 RangeEnd，区分历史保留期与刷新期。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["增量刷新", "RangeStart", "RangeEnd", "分区"]
sources:
  - title: "配置增量刷新和实时数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/incremental-refresh-configure"
  - title: "查询折叠示例 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/query-folding-examples"
  - title: "使用参数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/power-query-query-parameters"
---

# 增量刷新窗口与分区边界

Desktop 加载样本区间，服务应用策略时为每个分区提供边界。

1. 在 Power Query 编辑器打开**开始 → 管理参数**。按大小写创建 `RangeStart` 和 `RangeEnd`，类型均为**日期/时间**，当前值限定小段样本。

2. 按 `[Stamp] >= RangeStart and [Stamp] < RangeEnd` 筛选时间戳。仅一端含等号，避免相邻分区重复读取边界行。

![相邻分区](./assets/controls.svg)

3. 若连接器支持，用**查看本机查询**检查两项条件。选**关闭并应用**，在**表视图**右键单击表 → **增量刷新**。

4. 启用策略。例如保留三年、刷新最近七天。**检测数据更改**使用另一列修改时间，无法识别物理删除。

5. 发布后在服务刷新语义模型。首次刷新载入保留期内的历史数据，后续刷新通常只处理近期窗口。
