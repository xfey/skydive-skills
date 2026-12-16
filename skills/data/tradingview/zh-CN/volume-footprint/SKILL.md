---
name: tradingview-volume-footprint
title: "成交量轨迹图的单元格与失衡"
description: "读取单根K线内各价位的成交量，设置聚合粒度与高亮条件。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["买入与卖出", "差值", "失衡"]
sources:
  - title: "TradingView · 成交量轨迹图表：完整指南"
    url: "https://cn.tradingview.com/support/solutions/43000726164/"
  - title: "TradingView · 高级日内图表类型"
    url: "https://cn.tradingview.com/support/solutions/43000758617/"
---

# 成交量轨迹图的单元格与失衡

**图表类型 → 成交量轨迹 → 设置 → 商品代码**。横向放大，直至每根K线内能容纳各价位的单元格。

- 调整行大小或**每行跳动数**。增大分组会合并相邻价位，并改变各行合计。

- **买入与卖出**在左侧显示卖量，右侧显示买量。**差值**为买量减卖量，**总计**为两者之和。

![买入与卖出 — 左卖 · 右买 · 差值 — 买量 − 卖量 · 失衡 — 对角比较](./assets/controls.svg)

- **集群**使用等宽单元格，**分布图**按成交量显示条形。打开 **POC** 标记每根K线内成交量最大的行。

- **失衡**将买量与下一行卖量比较，或将卖量与上一行买量比较。设置百分比阈值及连续行数以突出堆叠失衡。

- 方向分类取决于可用逐笔或K线内数据。即使图表周期相同，数据粒度变化也会影响历史明细。
