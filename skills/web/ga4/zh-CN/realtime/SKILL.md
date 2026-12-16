---
name: ga4-realtime
title: "实时概览与用户概况"
description: "检查传入流量，区分随机用户概况与指定调试设备。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "实时概览", "实时概览与用户概况"]
sources:
  - title: "实时报告"
    url: "https://support.google.com/analytics/answer/9271392?hl=zh-Hans"
  - title: "监控 DebugView 中的事件"
    url: "https://support.google.com/analytics/answer/7201382?hl=zh-Hans"
---

# 实时概览与用户概况

**报告 → 实时概览**

1. 在报告中打开**实时**。比较过去 5 分钟与 30 分钟的活跃用户数。分钟视图滚动更新，不受常规报告日期范围限制。

2. 用**添加比较项**限定可用的平台或数据流。触发易识别的事件，在按事件名称统计的事件数卡片中查找。

3. 点击事件查看可用参数。再检查单独的关键事件卡片，确认新标记是否生效。

![过去 5 分钟 → 活跃用户 → 最新访问 · 过去 30 分钟 → 按名称列出事件 → 滚动活动 · 用户概况 → 单个访客 → 设备与事件](./assets/realtime.svg)

4. 点**查看用户概况**。用首张卡片的箭头切换用户，检查设备、最近活动和用户属性。

5. 概况抽取活跃用户展示。要跟踪指定浏览器，连接 Tag Assistant 并选**管理 → 数据显示 → DebugView → 调试设备**。归因请使用完成处理的报告。
