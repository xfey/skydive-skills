---
name: tableau-date-filters
title: "相对日期窗口与最新日期预设"
description: "区分滚动日历周期、固定区间与工作簿中最新的可用日期。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["相对日期", "日期范围", "最新日期"]
sources:
  - title: "Tableau · 筛选数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering.htm"
  - title: "Tableau · 创建相对日期筛选器"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/qs_relative_dates.htm"
  - title: "Tableau · Tableau 的操作顺序"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/order_of_operations.htm"
---

# 相对日期窗口与最新日期预设

数据源刷新滞后时，当前日历日期与最新记录日期可能不同。

1. 把日期拖到**筛选器**，选**相对日期**并设单位与数量。过去三个月包含本月整月，也包括本月尚未到来的日期。

2. 选**日期范围**可固定起止边界。若使用离散日期部分，选一个月份编号可能包含多个年份的同月。

![相对日期 · 固定范围 · 最新日期](./assets/controls.svg)

3. 离散日期筛选器可在**常规**中选**打开工作簿时筛选出最新日期值**，从数据初始化选择。

4. 最新日期在数据源筛选后、上下文筛选前确定，再作为维度筛选器应用。较窄的工作表上下文可能完全排除该日期。
