---
name: tradingview-interval-visibility
title: "按时间周期控制绘图和指标可见性"
description: "仅在选定周期类别或数值范围内显示对象。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["周期可见性", "可见性", "时间周期", "对象树"]
sources:
  - title: "TradingView · 如何在不同的时间周期设置绘图可见性"
    url: "https://cn.tradingview.com/support/solutions/43000484410/"
  - title: "TradingView · 如何快速调整绘图或指标的可见性"
    url: "https://cn.tradingview.com/support/solutions/43000686263/"
---

# 按时间周期控制绘图和指标可见性

**双击绘图 → 设置 → 可见性**。指标则点击图例齿轮 → **可见性**。

- 勾选分钟、小时、天等需要显示的周期类别。取消某一类别即可在该类周期全部隐藏。

- 有范围字段时设置上下限。分钟范围选 15–60 时，5 分钟图隐藏，15 和 30 分钟图显示。

![5 分钟 — 低于下限 · 15–60 分钟 — 显示 · 1 天 — 未勾选](./assets/controls.svg)

- 右键对象 → **周期可见性**可根据当前周期套用预设。浮动工具栏的**…**也有此入口。

- 重新打开可见性细调预设。该设置按图表周期过滤显示，与指标自身的计算周期相互独立。

- 对象仍未出现时，检查**对象树**中对象及上级组的眼睛图标，再查看全局隐藏开关和当前商品。
