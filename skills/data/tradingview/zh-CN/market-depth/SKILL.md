---
name: tradingview-market-depth
title: "市场深度阶梯与价格步长"
description: "读取买卖盘列，区分价格阶梯操作与普通订单面板。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["市场深度", "价格步长", "活动订单"]
sources:
  - title: "TradingView · 市场深度（DOM）：它是什么以及交易者如何使用它"
    url: "https://cn.tradingview.com/support/solutions/43000516459/"
  - title: "TradingView · 如何在DOM中使用可调价格步长"
    url: "https://cn.tradingview.com/support/solutions/43000765952/"
  - title: "TradingView · 我可以如何得到level 2的数据？"
    url: "https://cn.tradingview.com/support/solutions/43000480004/"
---

# 市场深度阶梯与价格步长

**交易 → 订单旁的 DOM** 打开市场深度。完整深度需要支持 Level 2 的连接和商品。仅连接模拟账户无法提供该数据源。

- 中央为价格阶梯，左侧对应买量，右侧对应卖量。空白档位可能表示缺少深度数据。

- 纵向滚动查看其他档位，点击居中按钮将当前价格移回可见区域。

![市场深度 — 买量 · 价格 · 卖量 · 价格步长 — 合并档位 · 活动订单 — 行标签](./assets/controls.svg)

- 在可用时打开阶梯上方的**价格步长**下拉框。增大步长会合并相邻档位并重算显示数量。

- 两侧单元格是下单控件。在支持的模拟连接中，右键某行查看该价位可用的订单类型。数量取自 DOM 的数量字段。

- 订单标签对齐活动价格。标签旁的 × 取消单个订单，**CXL ALL** 作用于当前商品的所有活动订单。
