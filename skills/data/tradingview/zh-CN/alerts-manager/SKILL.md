---
name: tradingview-alerts-manager
title: "警报管理器、克隆、预设与日志"
description: "暂停规则、复用条件，区分当前状态与历史触发记录。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["警报管理器", "克隆", "警报预设", "警报日志"]
sources:
  - title: "TradingView · 管理警报"
    url: "https://cn.tradingview.com/support/solutions/43000595311/"
  - title: "TradingView · 警报预设"
    url: "https://cn.tradingview.com/support/solutions/43000774194/"
  - title: "TradingView · 如何设置警报"
    url: "https://cn.tradingview.com/support/solutions/43000595315/"
---

# 警报管理器、克隆、预设与日志

**右侧工具栏 → 警报 → 警报管理器**。按代码、名称、创建或触发时间排序。双击一行编辑定义。

- 用**停止**暂停、**恢复**重启。查看状态可区分手动停止、到期和已触发的一次性警报。

- 右键选择可用的**克隆**。创建前修改副本的名称、阈值与到期时间。原警报保留自己的设置。

![警报管理器 — 停止 · 恢复 · 克隆 — 独立副本 · 警报日志 — 事件 → CSV](./assets/controls.svg)

- 警报保留创建时的指标参数。要使用新的脚本输入，需从更新后的图表重新创建。

- 需要反复使用时，在创建窗口选**预设 → 保存警报预设…**。预设不保留固定数值字段、绘图对象和 Webhook 地址，需重新填写。

- 打开**警报日志 → 选项**查看触发记录并导出 CSV。日志单独保存过去的事件，警报列表用于编辑规则。
