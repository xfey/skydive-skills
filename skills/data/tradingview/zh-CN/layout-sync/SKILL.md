---
name: tradingview-layout-sync
title: "布局内同步与图表分组"
description: "分别联动商品、周期、十字光标与可见日期范围。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["同步到所有图表", "商品代码", "周期", "十字线", "日期范围"]
sources:
  - title: "TradingView · 如何同步我布局的图表？"
    url: "https://cn.tradingview.com/support/solutions/43000629992/"
  - title: "TradingView · 如何在多图表上同步日期范围"
    url: "https://cn.tradingview.com/support/solutions/43000670346/"
  - title: "TradingView · 如何同步选定的图表"
    url: "https://cn.tradingview.com/support/solutions/43000761094/"
---

# 布局内同步与图表分组

**布局设置 → 同步到所有图表**。先打开多图网格，再逐项启用需要联动的字段。

- **商品代码**同步代码切换。关闭**周期**后，各图切换商品时仍保留各自的K线时长。

- **周期**同步时间周期的更改。关闭商品同步时，不同商品可以共用同一K线时长。

![商品 · 周期 — 按表情分组 · 十字光标 — 联动指针 · 日期范围 — 联动可见窗口](./assets/controls.svg)

- 要局部联动，启用商品或周期，再从各图状态行的**商品/周期图表同步**选择相同表情。取消勾选即可退出分组。

- **十字线**联动光标位置。**时间**在各图间同步定位到同一时刻，各图周期可不同。

- **日期范围**同步滚动或缩放后的可见起止日期。时段与周期不同，窗口内的K线根数仍可能不同。
