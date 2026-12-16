---
name: notion-donut-charts
title: "环状图切片、图例与明细下钻"
description: "环状图按类别拆分指标，点击切片可查看对应记录。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["环状图", "图例", "切片"]
sources:
  - title: "图表视图"
    url: "https://www.notion.com/zh-cn/help/charts"
---

# 环状图切片、图例与明细下钻

环状图按类别拆分指标，点击切片可查看对应记录。

1. 输入 `/chart`，选择 `环状图` 及数据库。在 `数据 → 每个切片代表` 中指定分组属性。

2. 在 `显示内容` 中选择指标。计数让每条记录权重相同，求和则按数字值确定切片大小。

3. 用 `排序方式` 和组旁的眼睛图标排列或隐藏类别。浏览时也可点击图例中的类别隐藏该组。

![环状图 — 各项占比 · 图例 — 切换类别 · 切片 — 匹配页面](./assets/diagram.svg)

4. 在 `样式 → 颜色` 选择 `彩色` 区分切片。在 `更多样式选项` 中开启 `在中心显示数值`。

5. 点击切片查看底层记录。要保存静态矢量副本，选 `••• → 将图表另存为... → 下载 SVG`。
