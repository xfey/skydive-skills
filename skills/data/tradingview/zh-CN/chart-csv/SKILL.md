---
name: tradingview-chart-csv
title: "导出图表数据与指标值到 CSV"
description: "控制已载入的历史范围，选择网格中需要下载的图表。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["下载图表数据", "导出图表数据", "CSV", "开高低收"]
sources:
  - title: "TradingView · 如何导出图表数据"
    url: "https://cn.tradingview.com/support/solutions/43000537255/"
  - title: "TradingView · 如何以表格形式查看图表数据"
    url: "https://cn.tradingview.com/support/solutions/43000765410/"
  - title: "TradingView · TradingView布局：快速指南"
    url: "https://cn.tradingview.com/support/solutions/43000746975/"
---

# 导出图表数据与指标值到 CSV

**顶部工具栏 → 管理布局 ▾ → 下载图表数据…**（也称**导出图表数据…**）。在对话框中选择来源图表。

- 下载前设定商品、时段、图表类型与周期。合成K线和调整价格可能改变导出数值。

- 向更早日期滚动或拖动时间轴可载入更多历史。文件范围受已载入数据与可用K线历史限制。

![已载入K线 — 向左回看 · 图表数据 — 开高低收与指标 · 下载 — CSV](./assets/controls.svg)

- 添加需要数值输出的指标。右键图表 → **表格视图**可查看时间戳与可见曲线的值。

- 若有时间格式选项，**UNIX** 使用纪元时间戳，**ISO** 显示可读日期和时间。导入电子表格时保留时间字段。

- 点击**下载**。查看首尾时间戳和列名。绘图与图表样式保存在布局中，没有对应的价格列。
