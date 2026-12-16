---
name: power-bi-mark-date-table
title: "标记为日期表与自动日期/时间"
description: "为经典时间智能指定统一日历，替换隐藏的日期层次结构。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["标记为日期表", "自动日期/时间", "时间智能"]
sources:
  - title: "在 Power BI Desktop 中设置和使用日期表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-date-tables"
  - title: "在 Power BI Desktop 中应用自动日期/时间 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-auto-date-time"
  - title: "Power BI Desktop 中日期表的设计指南 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/model-date-tables"
  - title: "Power BI Desktop 中的动态 M 查询参数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# 标记为日期表与自动日期/时间

共用日期维度可让多张事实表接受同一套年、期间和日筛选。

1. 在**建模 → 新建表**输入 `CalendarDays = CALENDARAUTO()` 生成完整自然年，也可用 `CALENDAR` 指定起止日期。

2. 日期列要唯一、连续且无空值。日期/时间列的时分秒须一致，匹配的事实表键应去除时间部分。

![日期列验证](./assets/controls.svg)

3. 选表 → **表工具 → 标记为日期表**，指定日期列。使用基于日历的时间智能时，可从**日历选项**进入该设置。

4. 向事实表日期建立 `1:*` 活动关系。用维度中的年、月列替换视觉对象中自动层次结构的字段。

5. 在**文件 → 选项和设置 → 选项 → 当前文件 → 数据加载**取消**自动日期/时间**。这会移除隐藏日期表，全局设置仅影响新文件。
