---
name: tradingview-position-drawing
title: "多头与空头仓位绘图参数"
description: "读取图上入场、目标、止损、风险回报比与估算数量。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["多头仓位", "空头仓位", "风险回报比", "账户规模"]
sources:
  - title: "TradingView · 如何使用多头和空头绘图工具？"
    url: "https://cn.tradingview.com/support/solutions/43000475660/"
  - title: "TradingView · 多头仓位"
    url: "https://cn.tradingview.com/support/solutions/43000517002/"
  - title: "TradingView · 空头仓位"
    url: "https://cn.tradingview.com/support/solutions/43000516992/"
---

# 多头与空头仓位绘图参数

**左侧工具栏 → 预测和测量工具 → 多头仓位 / 空头仓位**。点击放置入场基准线。此操作只创建绘图。

- 分别拖动目标和止损边界。多头目标在入场线上方，止损在下方。空头两者位置相反。

- 双击 → **输入**填写精确价格。风险回报比标签用目标到入场的绝对距离除以止损到入场的绝对距离。

![多头仓位 — 目标在上 · 空头仓位 — 目标在下 · 数量 — 风险金额 ÷ 单位损失](./assets/controls.svg)

- 填写**账户规模**与**风险**。风险可填金额或百分比，选百分比时以账户规模乘该比例得到金额。

- 按风险计算的数量为风险金额依次除以止损距离、点值和每手数量。止损距离为零时该除法无定义。

- 显示的**数量**取计算结果和杠杆上限中的较小值，再按数量精度处理。开启**样式 → 始终显示统计**后，取消选中仍可见标签。
