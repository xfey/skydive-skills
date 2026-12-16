---
name: ga4-user-lifetime
title: "用户生命周期、首次获取与百分位"
description: "比较指定期间内活跃用户的生命周期价值分布。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "模板库", "用户生命周期"]
sources:
  - title: "用户生命周期"
    url: "https://support.google.com/analytics/answer/9947257?hl=zh-Hans"
---

# 用户生命周期、首次获取与百分位

**探索 → 模板库 → 用户生命周期**

1. 在**变量**中设置开始日期。结束日期固定为昨天。日期窗口筛选期间活跃的用户。

2. 这些用户的生命周期指标可含起始日期之前的活动。缩短日期范围会改变入选人群，早期购买仍可能计入。

3. 将首次互动来源或广告系列维度放入行。导入生命周期收入或互动指标，放到**值**。

![日期范围前 → 早期收入 → 计入价值 · 活跃窗口 → 筛选用户 → 截至昨天 · 生命周期价值 → 中位数与 P90 → 比较分布](./assets/user-lifetime.svg)

4. 将总计和平均值与第 50、90 百分位对照。若均值高而中位数低，较多价值可能集中在少数用户身上。

5. 标准媒体资源超过 100 万用户时查看质量指示器是否抽样。比较登录活动与设备级总计之前，先核对报告中使用的 ID。
