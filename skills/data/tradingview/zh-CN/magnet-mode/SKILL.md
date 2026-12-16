---
name: tradingview-magnet-mode
title: "磁铁模式与开高低收吸附"
description: "在放置锚点或编辑已有节点时临时切换吸附。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["磁铁模式", "弱磁铁", "强磁铁", "开高低收"]
sources:
  - title: "TradingView · 磁铁模式"
    url: "https://cn.tradingview.com/support/solutions/43000722509/"
  - title: "TradingView · 绘图点没有捕捉到OHLC值"
    url: "https://cn.tradingview.com/support/solutions/43000472715/"
  - title: "TradingView · TradingView提供的绘图工具"
    url: "https://cn.tradingview.com/support/solutions/43000703396/"
---

# 磁铁模式与开高低收吸附

**左侧工具栏 → 磁铁 ▾**（磁铁模式）。选择**弱磁铁**或**强磁铁**，再启用带价格锚点的绘图工具。

- 弱磁铁在指针接近开盘、最高、最低或收盘价时吸附。远离这些价位即可自由放点。**吸附到指标**还能将指标曲线纳入吸附范围。

- 强磁铁把锚点强制吸附到光标所在K线最接近的开高低收值。

![弱磁铁 — 靠近价格才吸附 · 强磁铁 — 最近的开高低收 · 临时切换 — ⌘ / Ctrl](./assets/controls.svg)

- 绘制时按住 `⌘`（`Ctrl`）临时反转吸附状态。磁铁已开启时，按住该键可自由放点。

- 重新吸附端点时，先选中绘图，再按住修饰键移动节点。松开按键恢复原设置。

- 放大图表分开相邻K线，或在**设置 → 坐标**输入精确K线位置和价格。按住修饰键拖动对象主体则会克隆。
