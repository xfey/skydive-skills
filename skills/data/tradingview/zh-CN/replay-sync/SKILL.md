---
name: tradingview-replay-sync
title: "多图同步回放与历史模拟"
description: "协调不同周期的回放，区分回放交易与使用当前行情的控件。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["所有图表", "自动间隔", "回放交易"]
sources:
  - title: "TradingView · 如何打开K线回放？"
    url: "https://cn.tradingview.com/support/solutions/43000474024/"
  - title: "TradingView · 如何选择K线回放的回放间隔"
    url: "https://cn.tradingview.com/support/solutions/43000739158/"
  - title: "TradingView · 学习在历史数据上交易"
    url: "https://cn.tradingview.com/support/solutions/43000691889/"
---

# 多图同步回放与历史模拟

**多图布局 → K线回放 → 所有图表**。在一张图选择起始K线。网格内各图的截断线跟随同一时间。

- 切换单图模式仅回放活动单元格。标准蜡烛图支持回放。价差图、逐笔图及非标准图表有回放限制。

- **自动选择间隔**使用各图兼容的公共步长。2 分钟图与 17 分钟图的公共更新间隔为 1 分钟。

![所有图表 — 共用截断时刻 · 自动间隔 — 2 分与 17 分 → 1 分 · 回放交易 — 仅本次会话](./assets/controls.svg)

- 已有服务器警报、自选表报价及模拟交易订单仍使用当前行情。回放时不能新建服务器警报，也无法使用固定范围成交量分布图。

- 需要历史模拟成交时打开**回放交易**。播放前在该面板设置初始资金、币种及佣金。面板内订单跟随回放数据。

- 关闭会话前从回放报告导出**表现**或**交易列表**。这些记录不会写入模拟交易历史。
