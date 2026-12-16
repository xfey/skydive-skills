---
name: tradingview-deep-backtesting
title: "深度回测日期范围与更新"
description: "将报告计算范围扩展到已载入历史之外，再恢复图表时段。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["图表时段", "深度回测", "更新报告"]
sources:
  - title: "TradingView · 深度回测如何工作？"
    url: "https://cn.tradingview.com/support/solutions/43000666265/"
  - title: "TradingView · 为什么常规模式和深度回测的数据不匹配？"
    url: "https://cn.tradingview.com/support/solutions/43000666266/"
  - title: "TradingView · 对连续期货使用深度回测模式时有哪些限制？"
    url: "https://cn.tradingview.com/support/solutions/43000730038/"
---

# 深度回测日期范围与更新

**策略测试器 → 日期范围**。从**指标 → 技术指标 → 策略**添加策略，再选择回测起止日期。

- Premium 及以上方案选择自定义历史范围后自动启动深度回测。报告中的粉色标记表示该模式已启用。

- 计算使用商品可用历史，上限为两百万根K线和一百万笔交易。日内连续期货的历史可能更短。

![图表时段 — 已载入K线 · 深度回测 — 自定义历史 · 更新报告 — 仅更新报告](./assets/controls.svg)

- 更改起始日期可能改变累计或平滑计算的初值。比较报告时需统一商品、周期、日期与属性。

- 修改策略或设置后点击**更新报告**。深度回测结果仅出现在报告中，图上标记仍对应当前图表时段。

- 选择**重置为图表时段**回到已载入K线。逐笔周期不支持深度回测。
