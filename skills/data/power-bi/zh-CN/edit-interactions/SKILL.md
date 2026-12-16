---
name: power-bi-edit-interactions
title: "按来源和目标编辑交互"
description: "逐对指定视觉对象之间的筛选、突出显示或无交互行为。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["编辑交互", "交叉筛选", "交叉突出显示"]
sources:
  - title: "更改视觉对象在 Power BI 报表中的交互方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/service-reports-visual-interactions"
  - title: "Power BI中的切片器概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-slicers"
---

# 按来源和目标编辑交互

每个来源都有独立的对外交互设置，反向选择可以产生不同效果。

1. 先选来源图表或切片器 → **格式 → 编辑交互**。页内其他视觉对象上方会出现图标。

2. 目标选**筛选**后按选中子集重新求值，未匹配类别可能消失。

![同一选择下的三种目标响应](./assets/controls.svg)

3. **突出显示**保留原总量并强调匹配部分。仅兼容的视觉对象组合提供此选项。

4. 用**无**保留独立对照。页级筛选器和其他来源仍能影响该目标。

5. 选原目标配置反向交互。下钻另用**格式 → 应用向下钻取筛选器 → 整个页面**控制。
