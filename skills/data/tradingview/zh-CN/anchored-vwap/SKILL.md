---
name: tradingview-anchored-vwap
title: "锚定 VWAP 的起点与加权"
description: "移动计算起点，读取从锚点开始的累计成交量加权均价线。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["锚定VWAP", "AVWAP", "成交量加权"]
sources:
  - title: "TradingView · 锚定VWAP"
    url: "https://cn.tradingview.com/support/solutions/43000669764/"
  - title: "TradingView · 成交量加权平均价（VWAP）"
    url: "https://cn.tradingview.com/support/solutions/43000502018/"
---

# 锚定 VWAP 的起点与加权

**左侧工具栏 → 预测和测量工具 → 锚定VWAP**。点击开始累计的K线。

- 单个锚点确定起点。新数据到达时曲线随之后的K线延伸，无须第二个端点。

- 每个点取自锚点以来的价量乘积之和，除以同期累计成交量。成交量大的K线权重相应更高。

![锚点 — 首根纳入的K线 · 成交量加权均价 — Σ(P × V) / ΣV · 移动锚点 — 重新累计](./assets/controls.svg)

- 选中曲线，将起始控制点拖到另一根K线。累计值从新位置重算，后续各点也可能改变。

- 双击曲线修改颜色和粗细。比较两个起点时，再放置一条锚定曲线并用不同线型区分。

- 曲线缺失时查看数据源的成交量字段。累计成交量为零时均值无定义。切换时段与周期会改变输入K线。
