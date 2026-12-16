---
name: ga4-report-comparisons
title: "比较项条件与保存复用"
description: "组合多个维度值，并排比较不同数据子集。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["报告工具", "添加比较项", "+ 新建"]
sources:
  - title: "对报告应用对比功能"
    url: "https://support.google.com/analytics/answer/9269518?hl=zh-Hans"
---

# 比较项条件与保存复用

**报告 → 打开报告 → 添加比较项 → + 新建**

1. 点击报告上方的比较控件，选已保存的比较项或新建。保留**所有用户**作参照。

2. 选择**维度 → 平台**和完全匹配，同时选 Android、iOS。同一条件的多个值按“或”组合。

3. 点 **+ 添加新条件**，选**国家/地区 → 日本**。最多五个条件，按“且”组合。部分文本匹配区分大小写。

![条件一 → Android 或 iOS → 平台 · 条件二 → 国家为日本 → 且 · 比较项 → 日本 → 应用流量](./assets/report-comparisons.svg)

4. 点**应用**，对照不同颜色的数据系列。同一用户可进入多个比较项，直接相加会重复计数。

5. 要复用，编辑者可前往**管理 → 数据显示 → 比较项 → 新增比较项**，配置规则后点**保存**，命名并**确认**。报告标签上的 × 可移除当前比较项。
