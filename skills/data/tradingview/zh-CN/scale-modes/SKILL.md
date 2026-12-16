---
name: tradingview-scale-modes
title: "自动、对数、百分比与反转坐标"
description: "选择价格到纵向距离的映射方式，定位相对坐标的起算点。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["对数坐标", "百分比", "基准100", "翻转价格坐标", "自动"]
sources:
  - title: "TradingView · 如何配置您的超级图表"
    url: "https://cn.tradingview.com/support/solutions/43000748166/"
  - title: "TradingView · 如何启用自动缩放"
    url: "https://cn.tradingview.com/support/solutions/43000762826/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 自动、对数、百分比与反转坐标

**右键价格坐标**或打开坐标齿轮菜单。**自动**适配可见范围。拖动坐标手动缩放，双击恢复自动缩放。

- **常规**按相同价差等距排列。**对数**（对数坐标） `⌥L`（`Alt+L`）按相同比例等距排列，如 10→20 与 20→40。

- **百分比** `⌥P`（`Alt+P`）显示 `（价格/基准 − 1）× 100%`。基准取首个可见值，平移会影响整轴标签。

![常规坐标 — 10 · 20 · 30 · 对数坐标 — 10 · 20 · 40 · 基准为 100 — 100 → 125](./assets/controls.svg)

- **基准100** 显示 `100 × 价格/基准`。从 80 到 100 在这里读作 125，在百分比坐标读作 +25%。

- **翻转价格坐标** `⌥I`（`Alt+I`）让较大数值排在下方。原始价格和公式保持不变。

- 若叠加指标拉大自动范围，可选**仅缩放价格图表**。关闭后重新把其他参与缩放的曲线纳入范围。
