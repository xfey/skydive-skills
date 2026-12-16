---
name: tradingview-order-brackets
title: "模拟包围单与图上订单线拖动"
description: "附加止盈与止损子单，移动投影价位并查看联动状态。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["包围单", "止盈", "止损", "订单线"]
sources:
  - title: "TradingView · 订单包围单"
    url: "https://cn.tradingview.com/support/solutions/43000754951/"
  - title: "TradingView · 我想在图表上使用包围单"
    url: "https://cn.tradingview.com/support/solutions/43000659802/"
  - title: "TradingView · TradingView图表交易：主要功能和优势"
    url: "https://cn.tradingview.com/support/solutions/43000766334/"
---

# 模拟包围单与图上订单线拖动

**模拟交易 → 订单面板 → 止盈 / 止损**。在支持的模拟订单中勾选一个或两个包围单子项。

- 按可用单位填写 **TP** 和 **SL** 的价格或距离。提交前图上投影线分别显示主单与各附加价位。

- 对已有模拟订单或持仓，悬停在图上标签并将 TP 或 SL 控制点拖到价位。出现修改提示时再确认。

![包围单 — 止盈 · 止损 · 整体移动 — Shift 加拖动 · 关联退出 — 一单成交，另一单取消](./assets/controls.svg)

- 拖动活动订单线更改价格。按住 `Shift` 拖动可整体移动订单及包围单，保留相对价差。

- 主单成交后，关联退出单作用于产生的模拟持仓。一张关联退出单成交会取消另一张。

- 在**订单**查看各子单状态。标签隐藏时，到**图表设置 → 交易**启用订单与持仓显示。
