---
name: tradingview-adjustments
title: "股息调整、拆分与连续期货向后调整"
description: "区分公司事件标记与历史价格数据调整。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["ADJ", "股息", "拆分", "B-ADJ"]
sources:
  - title: "TradingView · 如何启用股息数据调整？"
    url: "https://cn.tradingview.com/support/solutions/43000590597/"
  - title: "TradingView · 拆分（Splits）"
    url: "https://cn.tradingview.com/support/solutions/43000629794/"
  - title: "TradingView · 如何为连续期货启用向后调整(Back-adjustment)？"
    url: "https://cn.tradingview.com/support/solutions/43000685266/"
---

# 股息调整、拆分与连续期货向后调整

**图表设置 → 商品代码 → 数据修改**。可用的调整选项随商品类型而变化。

- 在支持的股票上勾选**调整股息数据**，也可点击可用的 **ADJ**。历史价格会计入已分派的股息。

- **事件 → 股息 / 拆分**控制事件标记。点击拆分标记查看日期及新股数与原股数之比。

![ADJ — 股息调整 · 拆分 — 1 股拆为 2 股 · B-ADJ — 抵消换月价差](./assets/controls.svg)

- 在按拆分调整的序列中，1 股拆为 2 股后，此前价格按一半折算。隐藏标记不会撤销调整。

- 对 `ES1!` 等连续期货，选择**调整合约变更**或 **B-ADJ**。每次换月都会平移此前合约的价格。

- 偏移量取换月附近新旧合约日收盘价之差。差值为 +3 时，之前的历史价格加三点。部分合约不支持此功能。
