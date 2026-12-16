---
name: tradingview-chart-navigation
title: "前往日期、定点缩放与重置视图"
description: "定位指定时刻或自定义区间，快速返回最近的K线。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["前往日期", "自定义范围", "重置图表视图"]
sources:
  - title: "TradingView · 如何前往图表上的具体日期？"
    url: "https://cn.tradingview.com/support/solutions/43000482911/"
  - title: "TradingView · 应用新的时间周期后，如何保持图表位置及时更新？"
    url: "https://cn.tradingview.com/support/solutions/43000740649/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 前往日期、定点缩放与重置视图

**底部工具栏 → 前往到 → 日期** `⌥G`（`Alt+G`）。选择日期，在日内图上按当前图表时区填写时间。

- 用**自定义范围**指定起止两端。商品历史长度和周期的K线数量限制决定能载入多远。

- 水平拖动画布平移。图表获得焦点后，用 `←` 和 `→` 每次移动一根K线。

![前往日期 — ⌥G / Alt+G · 自定义范围 — 起点 → 终点 · 重置图表视图 — ⌥R / Alt+R](./assets/controls.svg)

- 指向目标并按 `⌘` 滚动滚轮（`Ctrl` 加滚轮）定点缩放。拖动底部时间轴调整K线间距。

- 在**设置 → 坐标和线条 → 时间坐标**中启用**改变周期时保存图表左边缘位置**，保留起始日期。

- 用**重置图表视图** `⌥R`（`Alt+R`）恢复默认取景。仅需重新适配纵轴时双击价格坐标。
