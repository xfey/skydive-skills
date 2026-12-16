---
name: tradingview-alert-conditions
title: "价格、指标与绘图警报"
description: "为服务器警报选择序列、运算符与边界。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["穿越", "进入通道", "绘图警报"]
sources:
  - title: "TradingView · 了解如何配置警报"
    url: "https://cn.tradingview.com/support/solutions/43000763312/"
  - title: "TradingView · 技术警报入门"
    url: "https://cn.tradingview.com/support/solutions/43000763315/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 价格、指标与绘图警报

**顶部工具栏 → 创建警报** `⌥A`（`Alt+A`）。设置**商品**与**条件**。价格坐标的 ＋ 菜单可预填价位。

- 选择**价格 → 穿越**检测双向穿越。**向上穿越**和**向下穿越**限定方向。**大于**检测持续状态。

- 指标警报需在条件中选择指标名及具体输出线。选择比较值或第二序列，再确认计算周期。

![穿越 — 任意方向 · 进入通道 — 外部 → 内部 · 绘图警报 — 随时间移动的边界](./assets/controls.svg)

- 给**进入通道**或**离开通道**设置上下界。**通道内**与**通道外**只测试位置，无须刚刚跨越边界。

- 右键支持警报的线条 → **在此添加警报…**，按各时刻的线值测试。斜线的比较价位会随时间变化。

- 设置触发频率、到期时间与通知，再点击**创建**。指标、绘图与通道条件计入技术警报。
