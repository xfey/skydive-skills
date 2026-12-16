---
name: tradingview-renko-range
title: "砖形图与范围K线"
description: "设定砖块大小或价格跳动范围，区分投影与已完成K线。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["砖形图", "ATR", "范围图"]
sources:
  - title: "TradingView · 了解砖形图"
    url: "https://cn.tradingview.com/support/solutions/43000502284/"
  - title: "TradingView · 了解范围图"
    url: "https://cn.tradingview.com/support/solutions/43000474007/"
  - title: "TradingView · 自定义图表周期 — 个性化您的分析"
    url: "https://cn.tradingview.com/support/solutions/43000543883/"
---

# 砖形图与范围K线

**图表类型 → 砖形图 → 设置 → 商品代码**。选择砖块大小的计算方法。每块砖表示一段价差，持续时间不固定。

- **传统**直接输入固定价差。砖块大小为 2 时，从 100 延续到 102 可形成同向砖。标准反转需从前收反向移动两格。

- **ATR** 按指定长度的平均真实波幅算大小。**百分比（LTP）**按最新价格计算并取整到最小变动单位。

![砖形图 — 固定砖块大小 · ATR — 按波动计算 · 范围图 — 10 × 0.25 = 2.5](./assets/controls.svg)

- 在可用时选择**收盘价**或 **OHLC** 作为来源。历史砖块由K线数据重建，细化来源周期可能改变结果。

- 选择**图表类型 → 范围图**，从周期菜单设定范围。最小变动为 0.25 时，`10R` 表示 2.5 个价格单位。

- 投影K线在确认前可能变化。单独统计已完成的K线，并从时间戳读取实际经过时间。
