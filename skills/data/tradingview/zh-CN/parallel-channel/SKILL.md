---
name: tradingview-parallel-channel
title: "平行通道与绘图模板"
description: "设定基线与偏移量，在同类工具间复用外观设置。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["平行通道", "通道层级", "绘图模板"]
sources:
  - title: "TradingView · 平行通道"
    url: "https://cn.tradingview.com/support/solutions/43000518117/"
  - title: "TradingView · 如何一次性应用模板到多个相同类型的工具？"
    url: "https://cn.tradingview.com/support/solutions/43000677801/"
---

# 平行通道与绘图模板

**左侧工具栏 → 趋势工具 → 通道 → 平行通道**。前两次点击确定基线跨度与斜率。

- 沿基线垂直方向移动，第三次点击确定平行边界。落点位于基线哪一侧决定偏移方向。

- 拖动基线端点旋转通道，拖动宽度控制点调整间距。拖动通道主体可保持形状整体平移。

![基线 — 第 1、2 点 · 宽度 — 第 3 点 · 绘图模板 — 复用样式](./assets/controls.svg)

- 双击 → **样式**。将一条层级设为 `0.5` 显示中线，分别调整边线与背景不透明度，再独立设置向左或向右延伸。

- 打开浮动工具栏的**绘图模板 → 另存为…**并命名。在另一个平行通道上选择该模板名称。

- 按住 `⌘` 点击（`Ctrl` 加点击）多选通道，通过右键菜单统一套用模板。各通道保留自己的锚点。
