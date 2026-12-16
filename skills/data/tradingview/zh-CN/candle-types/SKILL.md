---
name: tradingview-candle-types
title: "空心K线、成交量蜡烛图与平均K线"
description: "解读实体填充、宽度与合成开收盘价。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["空心K线", "成交量蜡烛图", "平均K线"]
sources:
  - title: "TradingView · 空心K线图解释"
    url: "https://cn.tradingview.com/support/solutions/43000745270/"
  - title: "TradingView · 了解成交量蜡烛图"
    url: "https://cn.tradingview.com/support/solutions/43000724995/"
  - title: "TradingView · 了解平均K线图（Heikin Ashi）"
    url: "https://cn.tradingview.com/support/solutions/43000619436/"
---

# 空心K线、成交量蜡烛图与平均K线

**顶部工具栏 → 图表类型**。选一种蜡烛图，双击K线打开**设置 → 商品代码**，调整实体、边框和影线。

- **空心K线图**在收盘高于开盘时留空，收盘低于开盘时填充实体。

- 颜色比较本根收盘与前收。默认配色下，绿色实心表示收盘低于本根开盘但高于前收。

![空心K线 — 收盘高于开盘 · 成交量蜡烛图 — 宽度反映成交量 · 平均K线 — 开高低收均值](./assets/controls.svg)

- **成交量蜡烛**（成交量蜡烛图）随成交量增大而加宽。高度和影线仍表示开高低收，仅凭宽度无法读取精确成交量。

- **平均K线图**的收盘取实际开高低收的均值。下一根开盘取上一根合成开盘与收盘的中点。

- 合成高低点同时覆盖合成实体与实际极值。切回**K线图**可读取原始开高低收序列。
