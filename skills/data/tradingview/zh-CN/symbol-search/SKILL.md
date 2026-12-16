---
name: tradingview-symbol-search
title: "商品代码搜索与交易所前缀"
description: "用交易所前缀区分同名代码，识别到期合约与连续期货。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["商品代码搜索", "交易所", "连续期货"]
sources:
  - title: "TradingView · TradingView商品代码搜索：资产查找技巧"
    url: "https://cn.tradingview.com/support/solutions/43000746682/"
  - title: "TradingView · 什么是1! 和2! 连续期货？"
    url: "https://cn.tradingview.com/support/solutions/43000483493/"
---

# 商品代码搜索与交易所前缀

**超级图表 → 左上角 → 商品代码搜索**。点击当前商品代码，或在图表获得焦点后直接输入字母。

- 输入公司名、代码或 ISIN，切换到**股票**、**期货**等分类缩小范围。

- 用交易所过滤器或直接输入 `NASDAQ:AAPL`。冒号前是交易所或数据提供商。

![商品代码搜索 — AAPL · 交易所 — NASDAQ:AAPL · 连续期货 — ES1! 与 ES2!](./assets/controls.svg)

- 在结果行核对交易场所和币种，选中该行即可替换活动图表的主序列。

- 展开期货根代码可选具体交割月。`CME_MINI:ES1!` 将各期近月合约依次拼接。

- `ES2!` 对应序列中的下一份合约。连续图换月时，指定月份合约的到期日保持不变。
