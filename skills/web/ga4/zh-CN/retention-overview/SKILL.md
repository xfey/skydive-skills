---
name: ga4-retention-overview
title: "留存率概览与回访同类群组"
description: "分别解读按天计算的留存曲线与回访用户互动度。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "留存率", "留存率概览"]
sources:
  - title: "[GA4]“留存率概览”报告"
    url: "https://support.google.com/analytics/answer/11004084?hl=zh-Hans"
  - title: "“生命周期”集合"
    url: "https://support.google.com/analytics/answer/12924233?hl=zh-Hans"
---

# 留存率概览与回访同类群组

**报告 → 留存率 → 留存率概览**

1. 设置获客日期范围，对照**新用户数**与**回访用户数**。同一用户的首次访问和回访都可能落在所选期间。

2. 在按同类群组显示的用户留存率卡片中，比较同期获取用户的第 1、7、30 天数据。各点衡量指定当天的回访。

3. 悬停查看留存曲线。第 0 天是初始人群。原有百人中第 7 天回访 12 人，留存率即 12%，无需第 1 天也回访。

![第 0 天 → 100 名新用户 → 基数 · 第 1 天 → 24 人回访 → 24% · 第 7 天 → 12 人回访 → 12%](./assets/retention-overview.svg)

4. 单独看同类群组用户互动度。即使留存率下降，回访人群的互动时间也可能上升。

5. 只比较已达到指定天数的同类群组。若用购买定义回访，打开**探索 → 同类群组探索**设定回访条件。
