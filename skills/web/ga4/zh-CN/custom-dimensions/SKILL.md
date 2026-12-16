---
name: ga4-custom-dimensions
title: "事件、用户和商品级自定义维度"
description: "将已收集的参数和用户属性注册为可选的报告字段。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "自定义维度", "创建自定义维度", "form_id", "items"]
sources:
  - title: "创建事件级范围的自定义维度"
    url: "https://support.google.com/analytics/answer/14239696?hl=zh-Hans"
  - title: "创建用户级范围的自定义维度"
    url: "https://support.google.com/analytics/answer/14239618?hl=zh-Hans"
  - title: "创建商品级范围的自定义维度"
    url: "https://support.google.com/analytics/answer/14239695?hl=zh-Hans"
---

# 事件、用户和商品级自定义维度

**管理 → 数据显示 → 自定义设置 → 自定义维度 → 创建自定义维度**

1. 先在**管理 → 数据显示 → DebugView**（调试视图）检查新事件。注册使字段可用于报告，值需要由代码或 SDK 发送。

2. 填写易读的**维度名称**。将**范围**设为**事件**，选择或按原大小写填写**事件参数**如 `form_id`。多个事件共用这个键时注册一次即可。

3. **用户**范围选择**用户属性**如 `member_tier`。**商品**范围选择 `items` 各条目内的**商品参数**如 `item_color`。

![事件 → form_id → 每次提交 · 用户 → member_tier → 用户属性 · 商品 → item_color → items 数组内](./assets/custom-dimensions.svg)

4. 点**保存**。创建后范围和来源键不可改。新数据通常需要 24 至 48 小时，再到**探索 → 变量 → 维度 → + → 自定义 → 导入**。

5. 商品字段搭配商品指标。避免将唯一 ID 设为维度，值过多会使报告行归入“其他”。注册前的参数值不会回填。
