---
name: tradingview-pin-scales
title: "固定、合并与锁定价格坐标"
description: "为序列分配坐标，缩放时保持价格与K线的比例。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["固定到坐标", "合并坐标", "锁定价格对K线比例"]
sources:
  - title: "TradingView · 价格坐标设置的地址已从指标/符号设置窗口中消失"
    url: "https://cn.tradingview.com/support/solutions/43000480202/"
  - title: "TradingView · 如何合并所有坐标为一个"
    url: "https://cn.tradingview.com/support/solutions/43000762827/"
  - title: "TradingView · 如何配置您的超级图表"
    url: "https://cn.tradingview.com/support/solutions/43000748166/"
---

# 固定、合并与锁定价格坐标

**序列图例 → … → 固定到坐标**。按字母选择已有坐标，或选择**新建左侧坐标**或**新建右侧坐标**。

- 固定到同一坐标的序列共用单位和纵向缩放。拖动该坐标会一起改变显示范围。

- 单位不同时，可为第二条序列新建价格坐标。按各自坐标读取最新值标签。

![固定到坐标 — 左侧 · 右侧 · 合并坐标 — 共用单位 · 锁定比例 — 价格 / K线](./assets/controls.svg)

- 右键坐标可将其移到另一侧。两根坐标移到同一侧后仍可独立缩放。

- **合并所有坐标为一个**会合并当前窗格的坐标。量级相差较大时一条线可能被压扁，重新固定到新坐标即可分开。

- **右键价格坐标 → 锁定价格对K线比例**使纵向价差与横向K线间距联动。解锁后可分别拉伸。
