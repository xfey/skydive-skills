---
name: tradingview-strategy-properties
title: "策略属性与模拟成交参数"
description: "设置初始资金、订单大小、费用和历史成交精度。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["初始资金", "订单大小", "佣金", "滑点", "K线放大器"]
sources:
  - title: "TradingView · 策略属性"
    url: "https://cn.tradingview.com/support/solutions/43000628599/"
  - title: "TradingView · 什么是K线放大器回测模式"
    url: "https://cn.tradingview.com/support/solutions/43000669285/"
  - title: "TradingView · 策略会在非标准图表类型（平均K线图，砖形图等）上产生不切实际的结果"
    url: "https://cn.tradingview.com/support/solutions/43000481029/"
---

# 策略属性与模拟成交参数

**策略图例 → 设置 → 属性**。这些参数用于历史模拟器，与模拟交易账户设置相互独立。

- **初始资金**设定起始余额。**基础货币**决定金额结果的单位，默认跟随商品币种。

- **订单大小**可按固定数量、金额或权益百分比计算。商品最小数量和脚本指定数量会限制结果。

![初始资金 — 基础货币 · 佣金 — 每单 · 百分比 · 滑点 — 跳数 × 最小变动](./assets/controls.svg)

- **佣金**可按成交额百分比、每份合约金额或每张订单金额计算。进场和出场均可能计费。

- **滑点**按最小跳动数作用于市价单和止损单成交。最小变动 0.25 时，两跳使模拟价格偏移 0.50。

- **K线放大器**采用可用的较低周期价格模拟K线内成交。用标准蜡烛图可让模拟器依据原始价格，避免使用合成图表数值。
