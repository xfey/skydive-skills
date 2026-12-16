---
name: power-bi-filter-scopes
title: "筛选范围、锁定与隐藏筛选卡"
description: "按报表、页和视觉对象施加限制，控制读者可修改的筛选卡。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["筛选器窗格", "视觉对象筛选器", "页面筛选器", "锁定筛选器"]
sources:
  - title: "在 Power BI 中向报表添加筛选器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-report-add-filter"
  - title: "Power BI 报表中筛选器的格式设置 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-report-filter"
---

# 筛选范围、锁定与隐藏筛选卡

不同层级的筛选会共同生效。未设独立条件的视觉对象仍继承页级和报表级筛选。

1. 打开**视图 → 筛选器**。选图表，把字段拖到此视觉对象的筛选区域。图表本身无需显示该字段。

2. 拖到页面级筛选区域可影响本页所有视觉对象。拖到**所有页面上的筛选器**则作用于整份报表。

![各筛选范围覆盖的视觉对象](./assets/controls.svg)

3. 用**基本筛选**勾选值，用**高级筛选**写条件。要按聚合值限制分组，在视觉对象级别添加度量值阈值。

4. 在筛选卡选**锁定筛选器**，读者可见但不能改。**隐藏筛选器**让阅读视图不显示该卡，条件仍生效。

5. 排查缺行时同时查看三个层级及切片器。清除单张卡片不会解除其他条件。
