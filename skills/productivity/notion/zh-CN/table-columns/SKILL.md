---
name: notion-table-columns
title: "表格属性可见性、冻结列与列计算"
description: "数据库一列对应一个属性，各表格视图分别决定显示方式和统计口径。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["表格", "冻结到该列", "计算"]
sources:
  - title: "表格视图"
    url: "https://www.notion.com/zh-cn/help/tables"
  - title: "视图、筛选、排序和分组"
    url: "https://www.notion.com/zh-cn/help/views-filters-and-sorts"
  - title: "数据库属性"
    url: "https://www.notion.com/zh-cn/help/database-properties"
---

# 表格属性可见性、冻结列与列计算

数据库一列对应一个属性，各表格视图分别决定显示方式和统计口径。

1. 点击视图旁的 `+ → 表格`。在滑杆菜单的 `属性可见性` 中点眼睛隐藏字段，拖动列标题调整顺序。

2. 拖动列标题边界调宽。在列菜单开启 `换行文本`，长内容会分行显示。

3. 在要固定的最后一列标题中选 `冻结到该列`，横向滚动时左侧保持可见。选 `取消冻结该列` 解除。

![表格 — 属性顺序 · 冻结到该列 — 固定左侧 · 计算 — 2 + 3 + 4 = 9](./assets/diagram.svg)

4. 打开列标题 → `计算`。`统计全部` 计算行数，`统计非空值` 排除空白，`统计唯一值` 去除重复值。

5. 数字列可选 `求和` 或 `中位数`。`日期范围` 计算最早到最晚日期的间隔。筛选视图可改变参与计算的行。
