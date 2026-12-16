---
name: tradingview-drawing-sync
title: "绘图的布局内同步与全局同步"
description: "设定新绘图的默认同步范围，单独更改已有对象。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["同步绘图", "布局内同步", "全局同步", "自动保存"]
sources:
  - title: "TradingView · 布局、图表、绘图、指标及其相互作用"
    url: "https://cn.tradingview.com/support/solutions/43000692404/"
  - title: "TradingView · 我想立即同步我的绘图对象"
    url: "https://cn.tradingview.com/support/solutions/43000659788/"
  - title: "TradingView · 我的绘图无法在图表或布局之间同步"
    url: "https://cn.tradingview.com/support/solutions/43000629998/"
---

# 绘图的布局内同步与全局同步

**左侧工具栏 → 同步绘图**。绘制前选择模式。已有对象需选中后打开自身的同步菜单。

- **不同步**将对象保存在当前布局的当前图表中。切回原商品时可再次看到。

- **在布局中同步**将对象共享到布局内的同一商品。代码看似相同时还需核对交易所前缀。

![不同步 — 当前图表 · 布局内同步 — 相同商品 · 全局同步 — 跨布局](./assets/controls.svg)

- **全局同步**覆盖使用该商品的其他布局和新建布局。周期可见性过滤仍然生效。

- 通过**管理布局 → 自动保存**让标签页、窗口和设备即时更新。关闭后需按 `⌘S`（`Ctrl+S`）手动保存。

- 缩小同步范围会从范围外的图表移除该对象。若想暂时隐藏并保留同步设置，使用眼睛图标。
