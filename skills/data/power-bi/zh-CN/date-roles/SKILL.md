---
name: power-bi-date-roles
title: "活动路径、角色扮演日期维度与 USERELATIONSHIP"
description: "为一个度量值切换日期键，或提供两个独立的日期切片器。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["角色扮演维度", "非活动关系", "USERELATIONSHIP"]
sources:
  - title: "活动与非活动关系指南 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/relationships-active-inactive"
  - title: "在 Power BI Desktop 中创建和管理关系 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-create-and-manage-relationships"
  - title: "USERELATIONSHIP | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/userelationship-function-dax"
---

# 活动路径、角色扮演日期维度与 USERELATIONSHIP

实线默认传播筛选，虚线表示已存在的非活动关系。

1. 在**模型视图**关联 `'Date'[Date]` 与 `Fact[StartDate]`，选中**激活此关系**。

2. 再连接 `Fact[EndDate]`，取消激活选项。两个键都应按天记录。

![两个日期角色，一条活动路径](./assets/controls.svg)

3. 定义 `Ended = CALCULATE(COUNTROWS(Fact), USERELATIONSHIP('Date'[Date], Fact[EndDate]))`。此次计算用结束日期路径替代起始日期路径。

4. 若需独立筛选起止日期，另建一张日期维度，分别建立活动关系。字段名中标明各自角色。

5. 行级安全性只沿活动关系传播。度量值临时启用的路径不能传递安全筛选。
