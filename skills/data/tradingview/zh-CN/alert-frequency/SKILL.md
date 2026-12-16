---
name: tradingview-alert-frequency
title: "警报频率、收盘确认与到期"
description: "控制重复触发，区分K线内事件与收盘确认。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["仅一次", "每根K线一次", "每根K线收盘一次", "每分钟一次", "到期时间"]
sources:
  - title: "TradingView · 警报频率之间的差异"
    url: "https://cn.tradingview.com/support/solutions/43000474415/"
  - title: "TradingView · 了解如何配置警报"
    url: "https://cn.tradingview.com/support/solutions/43000763312/"
  - title: "TradingView · “每根K线一次”警报问题"
    url: "https://cn.tradingview.com/support/solutions/43000741171/"
---

# 警报频率、收盘确认与到期

**创建警报 → 设置 → 触发**。频率选项取决于条件。简单价格比较可能仅提供**仅一次**与**每次**。

- **仅一次**在首次匹配后停止警报。**每次**允许警报在有效期间对后续匹配再次触发。

- **每根K线一次**在所选周期内首次满足时触发。同一根K线再次满足时不会重复触发。

![仅一次 — 触发后停止 · 每根K线一次 — 首次满足 · 每根K线收盘一次 — 收盘时判断](./assets/controls.svg)

- **每根K线收盘一次**在收盘时判断。盘中短暂满足而收盘前已消失的条件不会触发。

- **每分钟一次**在支持时每分钟最多触发一次，因此一根 15 分钟K线内可能有多次通知。

- 在**到期时间**设定日期与时间，或选可用的**无期限警报**。自选表警报必须设到期时间。停止状态可早于到期时间。
