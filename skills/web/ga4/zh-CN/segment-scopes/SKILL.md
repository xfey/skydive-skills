---
name: ga4-segment-scopes
title: "用户、会话与事件细分"
description: "对同一条件选择不同范围，确定保留哪些相关互动。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["细分与受众", "细分", "创建新细分"]
sources:
  - title: "细分生成工具"
    url: "https://support.google.com/analytics/answer/9304353?hl=zh-Hans"
  - title: "自由形式探索"
    url: "https://support.google.com/analytics/answer/9327972?hl=zh-Hans"
---

# 用户、会话与事件细分

**探索 → 自由形式 → 变量 → 细分 → + → 创建新细分**

1. 先选细分类型，再添加条件 `event_name = purchase`。类型决定探索日期范围内留下哪些记录。

2. **细分用户群**保留符合条件的用户活动，包括没有购买的访问。适合分析购买者的跨会话行为。

3. **会话细分集**保留发生购买的会话。这些会话中较早的网页浏览仍会计入。

![细分用户群 → 购买者 → 其全部访问 · 会话细分集 → 发生购买的会话 → 其中全部事件 · 事件细分集 → purchase → 只留匹配事件](./assets/segment-scopes.svg)

4. **事件细分集**只保留匹配事件。可以通过同一事件上的参数如 `currency = EUR` 进一步筛选。

5. 查看估算值，命名并**应用**。将细分拖入**细分对比**，最多并排四组。标签页过滤器会进一步限制所有组。
