---
name: wps-office-sheets-advanced-filter
title: "高级筛选条件区域与提取"
description: "用条件区域的行列位置表达同时满足与任选其一。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "高级筛选", "同一行", "分两行", "提取"]
sources:
  - title: "WPS表格筛选功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459961093967873"
  - title: "筛选高级模式功能使用指南"
    url: "https://help.wps.cn/c/wps-vip-service-hygn/2100068838794129409"
  - title: "WPS Sheets Filter Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117808629229334529-wps-sheets-filter-feature-guide-for-mac"
  - title: "How to Use Advanced Filter in Excel With Multiple Criteria"
    url: "https://www.wps.com/academy/how-to-use-advanced-filter-in-excel-with-multiple-criteria-quick-tutorials-1864498/"
---

# 高级筛选条件区域与提取

表格中展开 `数据 > 筛选 > 高级筛选`。部分版本高级模式需会员。简单勾选值可用普通 **筛选** 的表头箭头。

1. 在列表外另建条件区，复制原列标题。列表区域和条件区域都要包含标题行。

2. 同一行的条件为“且”。并排两列都用 **分数** 作标题，下方同一行分别填 `>=60` 和 `<90` 可限定区间。

![同一行 · 分两行 · 提取](./assets/sheets-advanced-filter.svg)

3. 另起一行表示“或”。不要把整行空白纳入条件范围，否则可能匹配全部记录。

4. 原地筛选会隐藏不符合的记录，复制到其他位置则提取结果。勾选 **选择不重复的记录** 可去重。改动条件后需重新执行。
