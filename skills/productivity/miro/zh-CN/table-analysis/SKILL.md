---
name: miro-table-analysis
title: "表格筛选、分组统计与行内公式"
description: "区分沿可见列向下汇总和逐行跨字段计算，设置数值条的显示范围。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["筛选记录", "纵向汇总", "横向运算"]
sources:
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
  - title: "Visual numbers in Tables"
    url: "https://help.miro.com/hc/en-us/articles/31356870414610-Visual-numbers-in-Tables"
---

# 表格筛选、分组统计与行内公式

区分沿可见列向下汇总和逐行跨字段计算，设置数值条的显示范围。

1. 在表格顶部选 `Filter → Add filter` 或 `Add filter group`，指定字段、比较条件和值，视图实时更新。

2. 在字段菜单选 `Sort ascending` 或 `Sort descending`，用 `Sort → Delete sort` 清除。选 `Group → Select a field` 分组，用 `Hide group` 隐藏一组。

3. 点数值列头 → `Show column calculation`，选 `Sum`、`Average`、`Count`、`Min`、`Max` 或 `Median`。筛选或分组变化时，底部按可见记录重算。

![筛选记录 · 纵向汇总 · 横向运算](./assets/diagram.svg)

4. 商务版和企业版选 `+ → Formula`，用 `+ − × ÷` 和括号组合数值字段与常量。类似 `(A + B) × 0.5` 的表达式会逐行计算。

5. 要直观比较，在数值或公式字段选 `… → Edit field → Display → Bar`。设置 `Min` 和 `Max`（百分比常用 0–100），开启 `Conditional colors` 设置阈值后保存。
