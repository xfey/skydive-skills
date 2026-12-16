---
name: tradingview-alert-combinations
title: "多条件警报与自选表警报"
description: "为单个商品组合条件，或对动态自选表逐项计算同一条件。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加条件", "周期", "自选表"]
sources:
  - title: "TradingView · 多条件警报"
    url: "https://cn.tradingview.com/support/solutions/43000761492/"
  - title: "TradingView · 自选表警报：您的交易优势"
    url: "https://cn.tradingview.com/support/solutions/43000739708/"
  - title: "TradingView · 了解如何配置警报"
    url: "https://cn.tradingview.com/support/solutions/43000763312/"
---

# 多条件警报与自选表警报

**创建警报 → 条件 → 添加条件**。配置下一项后点**添加**，点击任一条件预览可重新编辑。

- 支持的方案可对同一商品组合最多五项条件。各项须在同一次判断时全部成立，合计占用一个技术警报。

- 可组合价格、指标与绘图条件。使用不同周期时，触发频率按最小周期计算。不支持策略。

![添加条件 — 最多 5 项 · 周期 — 按最小周期 · 自选表 — 逐个商品判断](./assets/controls.svg)

- 多商品场景使用**自选表名称 ▾ → 在列表上添加警报…**，也可在警报的**商品**字段选择列表。

- 每个商品独立触发。新增商品会加入后续检查，移出商品会停止对该成员的检查。

- 设置到期时间并选择可用时段。延长时段包含支持的盘前与盘后数据，期货使用电子交易时段。
