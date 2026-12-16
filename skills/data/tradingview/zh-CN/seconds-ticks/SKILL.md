---
name: tradingview-seconds-ticks
title: "秒级周期与逐笔K线"
description: "区分经过时间、成交笔数和最小价格变动。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["秒级周期", "逐笔图", "范围K线"]
sources:
  - title: "TradingView · 什么是秒级周期"
    url: "https://cn.tradingview.com/support/solutions/43000762068/"
  - title: "TradingView · 什么是基于tick的时间周期"
    url: "https://cn.tradingview.com/support/solutions/43000709225/"
---

# 秒级周期与逐笔K线

**时间周期 → 秒 / Ticks**。可用选项取决于订阅和数据源，先选择支持的商品再展开列表。

- 秒级按时间划分窗口。标准选项有 1、5、10、15、30、45 秒。Ultimate 方案可输入 `20S` 或用**添加自定义周期**设为 1–299 秒。

- 逐笔周期按成交顺序分组。`10T` 每十笔结束一根K线，与耗时和每笔数量无关。

![秒级 — 每根 5 秒 · 逐笔 — 每根 10 笔 · 范围 — 10R = 10 个最小变动](./assets/controls.svg)

- 可选 1、10、100、1000 笔，不能自定义笔数。`10R` 则以最小价格变动为单位。

- 用十字光标查看时间戳。逐笔图上水平间距相同的K线，实际持续时间可能相差很大。

- 逐笔周期不支持服务器警报、K线回放和深度回测。切换到支持的时间周期后才可使用这些功能。
