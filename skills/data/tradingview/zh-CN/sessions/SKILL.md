---
name: tradingview-sessions
title: "交易时段、分隔线与时区"
description: "指定载入的日内K线范围，并调整时间轴的标注方式。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["RTH", "ETH", "时区", "交易时段分隔线"]
sources:
  - title: "TradingView · 我想访问延长时段数据"
    url: "https://cn.tradingview.com/support/solutions/43000502023/"
  - title: "TradingView · CME期货的常规和电子交易时段"
    url: "https://cn.tradingview.com/support/solutions/43000670909/"
  - title: "TradingView · 我无法删除图表上的蓝色垂直线"
    url: "https://cn.tradingview.com/support/solutions/43000762935/"
---

# 交易时段、分隔线与时区

**日内图 → 右下角 → RTH / ETH**，也可打开**设置 → 商品代码 → 交易时段**。快捷键为 `⌥⇧E`（`Alt+Shift+E`）。

- 股票的常规交易时段仅显示正常开市区间。延长交易时段还显示可用的盘前与盘后K线。

- 在**商品代码**中设置延长时段的底色。数据源没有延长时段时，右下角可能没有切换按钮。

![RTH — 常规时段 · ETH — 完整时段 · 交易时段分隔线 — 交易日边界](./assets/controls.svg)

- 对支持的 CME 期货，ETH 指电子交易时段。切换到较短的 RTH 只影响日内K线，日线保持原样。

- 点击底部时钟选择城市或**交易所**。选交易所会随商品切换时区。修改时钟只会改变时间标注。

- 右键时间轴 → **交易时段分隔线**，或在**设置 → 事件**中控制竖线。分隔线不改变纳入的时段。
