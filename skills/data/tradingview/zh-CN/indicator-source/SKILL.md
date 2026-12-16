---
name: tradingview-indicator-source
title: "将指标应用于另一指标的输出"
description: "连接两项指标的输入输出，确认实际使用的来源。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["指标叠加", "来源", "输出线", "外部输入"]
sources:
  - title: "TradingView · 如何将指标或策略应用于另一个指标？"
    url: "https://cn.tradingview.com/support/solutions/43000474048/"
  - title: "TradingView · 我看到“脚本不能依赖序列中连接的10个以上指标”错误"
    url: "https://cn.tradingview.com/support/solutions/43000602128/"
---

# 将指标应用于另一指标的输出

**来源指标图例 → … → 在此添加指标/策略…**。选择兼容的接收指标。右键曲线也可找到该命令。

- 如果两者都已添加，打开接收指标的**设置 → 输入 → 来源**下拉框。

- 选择来源指标及具体曲线名称。多线指标在同一根K线上可能输出多个不同数值。

![来源指标 — 两条曲线 · 来源 — 选择一条输出 · 第二个指标 — 派生序列](./assets/controls.svg)

- 例如，均线引用成交量曲线后单位为成交量。仅把均线移到成交量窗格不会改变计算来源。

- 外部曲线来自指标。策略可接收支持的输入，但不能通过此选择器提供曲线。部分指标没有来源选项。

- 修改上游输入会重算关联曲线。要断开关联，将接收方来源改回**收盘价**等价格字段。
