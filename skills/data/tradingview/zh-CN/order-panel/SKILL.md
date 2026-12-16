---
name: tradingview-order-panel
title: "模拟订单面板与订单类型"
description: "对比市价、限价、止损及止损限价单的表单与状态变化。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["订单面板", "市价单", "限价单", "止损单", "止损限价单"]
sources:
  - title: "TradingView · 模拟交易 — 主要功能"
    url: "https://cn.tradingview.com/support/solutions/43000516466/"
  - title: "TradingView · 掌握止损单"
    url: "https://cn.tradingview.com/support/solutions/43000754944/"
  - title: "TradingView · 了解止损限价单"
    url: "https://cn.tradingview.com/support/solutions/43000754945/"
---

# 模拟订单面板与订单类型

**交易 → 模拟交易 → 连接 → 订单**。可将订单面板停靠到图表旁，或分离为对话框。核对模拟账户标识。

- 选择商品与方向，按显示单位填写**数量**。订单面板会重算交易价值及所需保证金。

- **市价单**按下一可用模拟报价成交，无固定成交价。**限价单**要求填写价格，仅按该价格或更优价格成交。

![市价 — 当前报价 · 限价 — 限定价格 · 止损限价 — 触发 → 限价](./assets/controls.svg)

- **止损单**等待触发后转为市价单。模拟成交价可能不同于触发价。

- **止损限价单**分别设置触发价和限价。触发后的限价单可能仍未成交。可用时通过**有效期**设持续时间。

- 提交至模拟交易后，在**账户管理器 → 订单**查看活动、成交或已取消状态。成交数量在抵消前显示于**持仓**。
