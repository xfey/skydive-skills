---
name: tradingview-screener-columns
title: "筛选器列集、周期与自动刷新"
description: "在多个周期并列同一字段，控制表格更新频率。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["列集", "列设置", "自动刷新"]
sources:
  - title: "TradingView · 使用表格"
    url: "https://cn.tradingview.com/support/solutions/43000718744/"
  - title: "TradingView · 如何更改筛选器中的时间周期？"
    url: "https://cn.tradingview.com/support/solutions/43000723616/"
  - title: "TradingView · TradingView筛选器使用指南"
    url: "https://cn.tradingview.com/support/solutions/43000718885/"
---

# 筛选器列集、周期与自动刷新

**筛选器 → 表格视图 → 列集菜单**。选择**概览**或**表现**等预设生成表头。

- 点击表头右端的 **＋** 或按 `Shift+C`。搜索并选择字段以追加一列。

- 在列标题打开**列设置…**。添加两次涨跌幅，分别设置为 1D 和 1W，即可在同一行查看不同周期。

![列集 — Shift + C · 列设置 — 1D · 1W · 自动刷新 — 10 秒 · 1 分钟 · 关闭](./assets/controls.svg)

- 过滤器与表格列各有自己的参数。修改列周期不会改变过滤条件的周期。

- 拖动表头调整列序。从指定列选择升序或降序。移除列后，对应过滤条件仍可保持启用。

- 进入筛选器**设置 → 自动刷新**。按可用选项选择 10 秒、1 分钟或从不。调整刷新频率无法消除交易所数据延迟。
