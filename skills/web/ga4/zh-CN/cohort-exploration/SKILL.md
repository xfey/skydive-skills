---
name: ga4-cohort-exploration
title: "同类群组计入与返回计算"
description: "按获取周比较标准、滚动和累计返回口径。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "模板库", "同类群组探索"]
sources:
  - title: "同类群组探索"
    url: "https://support.google.com/analytics/answer/9670133?hl=zh-Hans"
---

# 同类群组计入与返回计算

**探索 → 模板库 → 同类群组探索**

1. 在**同类群组计入条件**选**首次接触**，按获取日期分组。改选事件可按相应活动分组。

2. 设置**返回条件**如 `purchase`。**同类群组粒度**可选每日、每周或每月。行表示进入时期，列表示进入后经过的时间。

3. **标准**统计当前时间段内的合格活动。第 2 周没回访的用户仍能计入第 3 周。

![第 3 周 → 标准 → 第 3 周返回 · 第 3 周 → 滚动 → 第 1、2、3 周都返回 · 第 3 周 → 累计 → 前三周任一周返回](./assets/cohort-exploration.svg)

4. **滚动**要求截至所选时段每期都满足返回条件。**累计**统计截至该时段任一期满足过条件的用户。

5. 在**值**中选活跃用户数，在**明细**中添加分组字段。对齐相同群龄的列，跳过尚未到达的单元格。即使开启 User-ID，同类群组仍按设备数据划分。
