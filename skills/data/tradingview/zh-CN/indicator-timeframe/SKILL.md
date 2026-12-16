---
name: tradingview-indicator-timeframe
title: "指标的多时间周期计算"
description: "将高周期数值映射到图表K线，控制更新时机。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["多时间周期", "等待收盘", "形成中的K线"]
sources:
  - title: "TradingView · 利用多时间周期分析"
    url: "https://cn.tradingview.com/support/solutions/43000591555/"
  - title: "TradingView · 自定义图表周期 — 个性化您的分析"
    url: "https://cn.tradingview.com/support/solutions/43000543883/"
---

# 指标的多时间周期计算

**指标齿轮 → 输入 → 计算 → 时间周期**。提供独立计算周期的指标才有此 MTF 下拉框。

- **图表**跟随当前周期。在 15 分钟图选择**1 小时**时按小时采样计算，完整一小时仍显示四根图表K线。

- 此时长度 20 表示 20 个小时样本。已明确指定小时时，单独更改图表周期不会改变这项选择。

![多时间周期 — 4 × 15 分钟 → 1 小时 · 等待收盘 — 已确认值 · 形成中的K线 — 数值仍会变化](./assets/controls.svg)

- 启用**等待时间周期收盘**，仅在每根高周期K线结束后给出新的确认值。

- 取消等待会在高周期K线形成过程中显示暂时值。这些数值在收盘前可能改变，重新载入后也可能不同。

- 选更低周期时，每根图表K线只显示内部最后一个值。可在图表周期菜单添加自定义周期来扩充共用列表。
