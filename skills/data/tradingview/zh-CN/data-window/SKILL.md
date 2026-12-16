---
name: tradingview-data-window
title: "数据窗口与图表表格视图"
description: "读取单根K线的开高低收与指标值，或逐行比较相邻数据。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["十字光标", "数据窗口", "表格视图"]
sources:
  - title: "TradingView · 超级图表入门指南"
    url: "https://cn.tradingview.com/support/solutions/43000746464/"
  - title: "TradingView · 如何以表格形式查看图表数据"
    url: "https://cn.tradingview.com/support/solutions/43000765410/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 数据窗口与图表表格视图

**右侧工具栏 → 对象树和数据窗口 → 数据窗口** `⌥D`（`Alt+D`）。将十字光标移到当前图表的一根K线上。

- 同时读取时间戳与开高低收。在同一时刻上下移动会改变光标价位，该K线收盘价保持原值。

- 展开指标条目查看同一时刻的读数。多线指标可分别列出各个已启用输出的数值。

![十字光标 — 所选K线 · 数据窗口 — ⌥D / Alt+D · 表格视图 — 最新在上](./assets/controls.svg)

- 空值可能表示历史长度不足，或较高周期尚未确认。空值与零含义不同。

- 右键图表空白处 → **表格视图**。每行对应一个时间点，每列显示可见序列或指标。

- 最新行位于顶部并自动更新。隐藏的指标不列入表格。从自选表切换商品可更新整表。
