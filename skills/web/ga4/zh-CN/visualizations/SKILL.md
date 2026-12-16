---
name: ga4-visualizations
title: "自由形式图表与细分维度"
description: "切换图表，重新分配细分维度、坐标轴指标与时间间隔。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "标签设置", "可视化"]
sources:
  - title: "自由形式探索"
    url: "https://support.google.com/analytics/answer/9327972?hl=zh-Hans"
  - title: "“探索”工具使用入门"
    url: "https://support.google.com/analytics/answer/7579450?hl=zh-Hans"
---

# 自由形式图表与细分维度

**探索 → 自由形式 → 标签设置 → 可视化**

1. 在**变量**中点 **+** 导入维度和指标。切换可视化之前复制标签页，保留原字段布局。

2. **表格**可放多个指标。**条形图**用于类别排名，**环形图**用于看占比。将类别放到**明细**，指标放到**值**。

3. 在**折线图**设置**粒度**和每维度折线数。检测异常时，延长训练期可利用更多历史数据，提高灵敏度会标出更多点。

![折线图 → 天 × 渠道 → 会话数 · 散点图 → 用户数 × 收入 → 每个来源一个点 · 地理分布图 → 国家/地区 → 活跃用户数](./assets/visualizations.svg)

4. **散点图**将两个指标分别放到 X、Y 轴，明细放维度。每个点代表一个维度值，例如一个来源。

5. **地理分布图**用国家/地区等地理细分维度和一个指标。解读空白区域前先检查数据点上限与过滤条件。
