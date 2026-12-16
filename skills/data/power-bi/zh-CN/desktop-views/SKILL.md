---
name: power-bi-desktop-views
title: "Desktop 各视图的操作范围"
description: "按任务选择视图，区分已加载的行、模型定义与查询结果。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["报表视图", "表视图", "模型视图", "DAX", "TMDL"]
sources:
  - title: "什么是 Power BI？ | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/fundamentals/desktop-what-is-desktop"
  - title: "在 Power BI Desktop 中使用表视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-data-view"
  - title: "在 Power BI Desktop 中使用建模视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-modeling-view"
  - title: "使用 DAX 查询视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/dax-query-view"
  - title: "使用 TMDL 视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-tmdl-view"
  - title: "Power BI Desktop 中的查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-query-overview"
---

# Desktop 各视图的操作范围

左侧图标切换同一文件的工作区。Power Query 会另开编辑器。

1. 在**报表视图**把字段放入视觉对象。选中数据点只影响报表上下文，源记录保持原样。

2. **表视图**显示已加载的数据。用列标题排序或筛选以检查取值。全部数据源都用 DirectQuery 时不显示此图标。

![从数据源到画布](./assets/controls.svg)

3. **模型视图**显示关系线和对象属性。将键列拖到另一张表的对应列可定义关系。

4. **DAX 查询视图**用 `EVALUATE` 返回表。**TMDL 视图**可生成定义脚本并应用元数据更改。

5. 要更改加载前的处理，选**开始 → 转换数据**。用**关闭并应用**将查询结果送入模型。
