---
name: tradingview-screener-export
title: "保存滤网、转入自选表与导出 CSV"
description: "分别保存可重复运行的条件、选定商品列表和表格快照。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["保存滤网", "自选表", "导出筛选结果", "CSV"]
sources:
  - title: "TradingView · 如何保存自定义滤网"
    url: "https://cn.tradingview.com/support/solutions/43000718804/"
  - title: "TradingView · 如何导出筛选器数据？"
    url: "https://cn.tradingview.com/support/solutions/43000474432/"
  - title: "TradingView · 如何将筛选器搜索结果添加到自选表？"
    url: "https://cn.tradingview.com/support/solutions/43000473930/"
---

# 保存滤网、转入自选表与导出 CSV

**筛选器 → 滤网名称 ▾ → 创建新滤网** `Shift+N`。设置过滤条件、当前列集、排序方向和视图。

- 选择**保存滤网** `⌘S`（`Ctrl+S`）并命名。模板同时保存启用和未启用的过滤按钮以及表格配置。

- 焦点在筛选器内时使用**打开滤网…**或 `.`。保存的条件按当前数据执行，结果成员可能变化。

![保存滤网 — 条件与列 · 自选表 — 所选行 · 导出结果 — CSV 快照](./assets/controls.svg)

- 按住 `Shift` 点击或按住 `⌘` 点击（`Ctrl` 加点击）选择行。右键 → **将选定商品添加到自选表**，选择目标列表。

- 自选表将选中商品保存为自己的条目。此后筛选结果变化不会改写这批条目。

- 要导出 CSV 快照，先设列和过滤器，再选**滤网名称 ▾ → 导出筛选结果**。导出针对结果表，与选中行操作分开。
