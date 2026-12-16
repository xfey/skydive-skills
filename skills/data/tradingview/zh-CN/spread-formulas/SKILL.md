---
name: tradingview-spread-formulas
title: "价差图表与公式商品"
description: "用算术运算组合商品，区分实时成图与日内历史重建。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["价差图表", "比值", "倒数", "公式商品"]
sources:
  - title: "TradingView · 价差图表解释"
    url: "https://cn.tradingview.com/support/solutions/43000502298/"
  - title: "TradingView · 为什么价差图表有不同的每日和日内计算？"
    url: "https://cn.tradingview.com/support/solutions/43000690935/"
---

# 价差图表与公式商品

**商品代码搜索 → 输入框**。输入 `1/EURUSD` 等数字开头的表达式时，先点击商品代码打开搜索框。

- 输入 `AAPL/SPY` 并按 `Enter` 绘制一条比值序列。需要时分别写出前缀，如 `NASDAQ:AAPL/AMEX:SPY`。

- 可用 `+`、`-`、`*`、`/` 组合常数和最多十个不同商品。`AAPL-2*SPY` 先将第二项乘二，再相减。

![比值 — AAPL / SPY · 倒数 — 1 / EURUSD · 加权价差 — A − 2 × B](./assets/controls.svg)

- 倒数会改变数值本身。**翻转价格坐标**只改变纵轴的读数方向。

- 注意各数据源的币种、时段和缺失K线。比值直接使用报价单位，不会自动换汇。

- 实时逐笔数据形成的极值可能在一分钟历史重建中丢失。刷新后日内高低点可能变化，日线分别用各项日值计算，极值可能与日内汇总不同。
