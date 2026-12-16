---
name: github-web-project-insights
title: "项目见解图表与数值汇总"
description: "对比当前合计值，或按时间追踪议题状态变化。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Insights", "Charts", "Time"]
sources:
  - title: "GitHub Docs · 关于 Projects 的见解"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/about-insights-for-projects"
  - title: "GitHub Docs · 创建图表"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/creating-charts"
  - title: "GitHub Docs · 配置图表"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/configuring-charts"
---

# 项目见解图表与数值汇总

1. 点项目的 **Insights** 图标 → **New chart**。从名称菜单重命名，在图表上方输入 `is:issue` 等筛选条件。

2. 点 **Configure → Layout** 选图表类型。比较离散类别时可用条形图。

3. 查看当前分布时选 **X-axis → Status**。用 **Group by** 按优先级等第二个字段细分各状态。

![待办 → 3 · 进行中 → 5 · 已完成 → 8](./assets/project-insights.svg)

4. 默认计量条目数。统计估算值时从 **Y-axis** 选求和、平均、最小或最大，再选数字字段。

5. 选 **X-axis → Time** 查看历史状态变化。它跟踪议题和拉取请求状态，无法还原任意自定义字段的全部变更。

6. 点 **Save changes**。见解不统计已存档和已删除的条目，因此清理项目后总数可能变化。
