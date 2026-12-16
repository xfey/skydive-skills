---
name: tradingview-compare-symbols
title: "比较商品叠加与独立窗格"
description: "选择共用百分比基准、独立价格坐标或单独的绘图区。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["比较商品", "叠加", "相同百分比坐标", "新窗格"]
sources:
  - title: "TradingView · 比较工具有什么用？"
    url: "https://cn.tradingview.com/support/solutions/43000543053/"
  - title: "TradingView · 价格坐标设置的地址已从指标/符号设置窗口中消失"
    url: "https://cn.tradingview.com/support/solutions/43000480202/"
---

# 比较商品叠加与独立窗格

**顶部工具栏 → 比较商品（＋）**。搜索第二个代码，悬停在结果上查看放置选项。

- **相同百分比坐标**叠加两条序列，以可见区左端各自的起始值为 0%。

- 平移或缩放会改变基准。交易时段不同，一条线的首个时间点可能缺少另一条线的数据。

![相同百分比坐标 — 首根可见K线为 0% · 新价格坐标 — 左侧与右侧 · 新窗格 — 共用时间轴](./assets/controls.svg)

- **新价格坐标**在同一窗格内保留独立单位。按序列对应的坐标读取标签。

- **新窗格**将新增序列放在下方，时间轴对齐。拖动分隔线调整高度。

- 用新增序列图例的齿轮修改线型，或用**… → 固定到坐标**重新分配坐标。点击图例的 × 移除序列。
