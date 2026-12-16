---
name: tradingview-bar-replay
title: "K线回放起点、速度与步进"
description: "在历史K线处截断图表，分别控制回放速度和步长。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["K线回放", "播放", "前进", "回放间隔"]
sources:
  - title: "TradingView · 如何打开K线回放？"
    url: "https://cn.tradingview.com/support/solutions/43000474024/"
  - title: "TradingView · 如何选择K线回放的回放间隔"
    url: "https://cn.tradingview.com/support/solutions/43000739158/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# K线回放起点、速度与步进

**顶部工具栏 → K线回放**。移动蓝色剪刀线到目标时刻并点击。回放图会隐藏之后的K线。

- 点击**播放 / 暂停**或按 `Shift+↓`。播放前或播放中都可调整速度，以控制实际时间内的更新次数。

- 暂停时点击**前进**或按 `Shift+→` 推进一次回放更新。一步可以短于一根图表K线。

![截断点 — 选择K线 · 播放 / 暂停 — Shift + ↓ · 前进一步 — Shift + →](./assets/controls.svg)

- 打开速度旁的**回放间隔**。15 分钟图设为 5 分钟更新时，三个完整步长覆盖一根完整K线。

- 选择**前往…**可重新放置截断点。可回放历史取决于数据源、周期和订阅。

- 点击**跳转到实时图表**返回当前，再点 × 关闭工具栏。回放中添加的绘图与指标可以保留。
