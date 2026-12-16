---
name: tradingview-range-measure
title: "临时测量与日期、价格范围绘图"
description: "读取两点间的跳动数、百分比、经过时间与K线数。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["测量", "价格范围", "日期范围", "日期和价格范围"]
sources:
  - title: "TradingView · 价格范围"
    url: "https://cn.tradingview.com/support/solutions/43000516996/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 临时测量与日期、价格范围绘图

**左侧工具栏 → 测量**，或按住 `Shift` 点击起点，再移到终点，临时调出标尺。

- 纵向读数显示带方向的价差、相对起点的变化率和跳动数。交换两点会改变百分比的分母。

- 横向读数给出K线数与经过时间。休市间隔计入时间，却不会增加图上的K线数。

![价格范围 — 价差 · 百分比 · 日期范围 — K线数 · 时间 · 日期和价格范围 — 双向测量](./assets/controls.svg)

- 要保留测量结果，打开**预测和测量工具 → 价格范围**并放置两个价位。测量时段则选**日期范围**。

- **日期和价格范围**以对角两点定位。拖动角点同时修改时间跨度与价格差。

- 双击范围 → **样式**选择文字与填充。在支持的日期范围中开启成交量可汇总区间K线的量。
