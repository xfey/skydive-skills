---
name: tradingview-fixed-volume-profile
title: "固定范围成交量分布图与价值区域"
description: "指定 FRVP 样本，按价格汇总成交量并定位 POC、VAH、VAL。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["固定范围成交量分布图", "FRVP", "POC", "VAH", "VAL"]
sources:
  - title: "TradingView · 固定范围成交量分布图"
    url: "https://cn.tradingview.com/support/solutions/43000707985/"
  - title: "TradingView · 固定范围成交量分布图"
    url: "https://cn.tradingview.com/support/solutions/43000480324/"
  - title: "TradingView · 成交量分布图指标：基本概念"
    url: "https://cn.tradingview.com/support/solutions/43000502040/"
---

# 固定范围成交量分布图与价值区域

**左侧工具栏 → 预测和测量工具 → 固定范围成交量分布图（FRVP）**。依次点击样本的首尾K线。

- 拖动任一端点可重算。在**输入**中关闭**向右延伸**固定样本，开启则继续纳入第二锚点之后的K线。

- **行布局 → 行数**指定目标行数。按整跳取整后实际行数可能改变。选择**每行跳动数**则固定行高。

![固定范围 — 起点 → 终点 · 行大小 — 每行跳动数 · 价值区域 — VAH · POC · VAL](./assets/controls.svg)

- 直方图在各价位横向延伸。**POC**（控制点）标出成交量最大的价格行。

- **价值区域成交量**指定从控制点向外累计的成交量占比，常见值为 70%。**VAH** 与 **VAL** 分别标出上下界。

- 用**样式**设置线条可见性与直方图位置。改变样本长度可能改变构建分布所用的较低周期。
