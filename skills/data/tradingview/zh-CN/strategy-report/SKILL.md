---
name: tradingview-strategy-report
title: "策略测试器指标与交易列表"
description: "打开策略报告，查看权益曲线单点并按标签页导出。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["策略报告", "策略测试器", "指标", "交易列表"]
sources:
  - title: "TradingView · TradingView策略测试器：如何开始"
    url: "https://cn.tradingview.com/support/solutions/43000764138/"
  - title: "TradingView · 如何导出策略数据？"
    url: "https://cn.tradingview.com/support/solutions/43000613680/"
  - title: "TradingView · 什么是策略、回测(backtesting)、和前测(forwardtesting)？"
    url: "https://cn.tradingview.com/support/solutions/43000562362/"
---

# 策略测试器指标与交易列表

**指标** `/` **→ 技术指标 → 策略**。选择策略后底部自动打开**策略测试器**（新版英文为 Strategy Report）。

- 用报告中的策略名确认活动脚本。普通指标只输出图形，不会生成该报告。每张图一次运行一个策略。

- **指标**显示权益曲线与汇总值。悬停曲线可将交易编号、时间戳与累计盈亏对应起来。

![策略测试器 — 单个策略 · 指标 — 权益 · 回撤 · 交易列表 — 逐行导出 CSV](./assets/controls.svg)

- **表现分析**按方向拆分合计。旧界面在**概览**和**表现摘要**中分别查看曲线与汇总表。

- 打开**交易列表**查看进出时间、价格、数量和净结果。最大浮盈与回撤记录交易期间的极值。

- 在目标标签页点击**下载**。交易列表 CSV 保存逐笔记录，汇总指标需单独下载。
