---
name: tableau-data-blending
title: "数据混合与活动链接字段"
description: "在工作表中混合独立聚合结果，定位辅助值缺失或多值的原因。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["主数据源", "辅助数据源", "混合关系"]
sources:
  - title: "Tableau · 混合您的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multiple_connections.htm"
  - title: "Tableau · 数据混合疑难解答"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multipleconnections_troubleshooting.htm"
---

# 数据混合与活动链接字段

每张工作表先使用的数据源决定成员范围，辅助数据源提供匹配的聚合结果。

1. 通过**数据 → 新建数据源**分别连接。把主键放到**行**，主数据源有蓝色勾，已使用的辅助数据源有橙色勾。

2. 键名不同时打开**数据 → 编辑混合关系 → 自定义 → 添加**，配对相同类型的字段。

![主数据源 · 活动链接 · 辅助数据源](./assets/controls.svg)

3. 在辅助数据源的**数据**窗格中单击键旁的链接图标。多启用一个链接，匹配就要满足更细的键组合。

4. 拖入辅助度量。Null 可能表示没有匹配，`ATTR()` 显示星号表示当前粒度下存在多个不同值。可增加更细的链接或明确指定聚合方式。
