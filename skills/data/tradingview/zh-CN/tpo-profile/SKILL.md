---
name: tradingview-tpo-profile
title: "时间价格机会分布图"
description: "设置 TPO 分布的时间块和价格行，读取字母密度。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["时间块大小", "每行跳动数", "TPO 控制点"]
sources:
  - title: "TradingView · 时间价格机会图表详解"
    url: "https://cn.tradingview.com/support/solutions/43000725590/"
  - title: "TradingView · 时间价格机会(TPO)指标"
    url: "https://cn.tradingview.com/support/solutions/43000713306/"
---

# 时间价格机会分布图

**图表类型 → 时间价格机会（TPO）→ 设置 → 商品代码**。用**周期**指定每个新分布何时开始。

- **时间块大小**细分周期。每个字母对应一个子时段，在该时段触及的每个价格行中出现一次。

- 选择自动**行大小**，或手动指定**每行跳动数**。最小变动 0.25 时，四跳组成高度为 1 的价格行。

![时间块大小 — A · B · C · 每行跳动数 — 价格分组 · TPO 控制点 — 时间块最多](./assets/controls.svg)

- 用**按时间块拆分**查看时间顺序。收拢分布后可横向比较各价位的时间块数量。

- 启用 **POC** 标出时间块最多的控制点。**VAH** 和 **VAL** 标出按指定时间块占比计算的价值区域上下界。

- 附加的**成交量分布图**按价位累计成交量。即使行边界一致，两种分布的控制点仍可能不同。
