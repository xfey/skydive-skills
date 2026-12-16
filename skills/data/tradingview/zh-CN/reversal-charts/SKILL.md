---
name: tradingview-reversal-charts
title: "卡吉图、点数图与新价线"
description: "辨别转向、换列与新增线条各自的触发条件。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["卡吉图", "点数图", "新价线"]
sources:
  - title: "TradingView · 学习使用卡吉图"
    url: "https://cn.tradingview.com/support/solutions/43000502272/"
  - title: "TradingView · 什么是点数图"
    url: "https://cn.tradingview.com/support/solutions/43000502276/"
  - title: "TradingView · 介绍新价线"
    url: "https://cn.tradingview.com/support/solutions/43000502273/"
---

# 卡吉图、点数图与新价线

**图表类型 → 卡吉图 / 点数图 / 新价线**。切换后打开**设置 → 商品代码**查看对应的反转参数。

- **卡吉图**在价格同向移动时延伸竖线。反向达到设定幅度时，绘制横向连接的肩部或腰部。

- 可用传统固定值或 ATR 计算幅度。越过前一肩部或腰部会改变线宽，变粗或变细不一定发生在转向处。

![卡吉图 — 反转幅度 · 点数图 — 反转 3 格 · 新价线 — 参考前 3 线](./assets/controls.svg)

- **点数图**用 X 逐格记录上移，用 O 记录下移。格子大小决定纵向一步的价差。

- 格子大小乘反转格数即换到反向列所需的变动。每格 2、反转 3 格时需移动 6 个价格单位。

- **新价线 → 线数**按已完成线条回看。设为 3 时，反转收盘须越过前三线的反向极值。区间内的收盘不会新增线条。
