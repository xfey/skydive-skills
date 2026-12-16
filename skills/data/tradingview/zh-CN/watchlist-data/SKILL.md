---
name: tradingview-watchlist-data
title: "自选表高级视图与 TXT 导入导出"
description: "配置报价列，导入导出带交易所前缀的商品列表。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["自选表", "高级视图", "上传列表", "TXT"]
sources:
  - title: "TradingView · 我想在自选表中添加或删除列"
    url: "https://cn.tradingview.com/support/solutions/43000487210/"
  - title: "TradingView · 自选表高级视图模式"
    url: "https://cn.tradingview.com/support/solutions/43000771546/"
  - title: "TradingView · 如何导入或导出自选表"
    url: "https://cn.tradingview.com/support/solutions/43000487233/"
---

# 自选表高级视图与 TXT 导入导出

**自选表 → 名称旁的…**。勾选最新价、涨跌、涨跌幅及成交量等报价列。拖动表头边界调整列宽。

- 点击右上角的**高级视图**。在**概览**中切换价格、表现、财务和技术等表格模式。

- 按自定义板块、交易所或币种分组。侧栏也会应用该分组。要恢复手动标题，切回自定义板块。

![列设置 — 最新价 · 涨跌幅 · 高级视图 — 分组报价 · TXT — 交易所:代码](./assets/controls.svg)

- 在报价表选择**下载列表为 TXT**。文件保存商品标识，不包含屏幕上的各项指标列。

- 导入时准备逗号分隔的 `.txt` 文件，带上交易所前缀，如 `NASDAQ:AAPL,NASDAQ:MSFT`。

- 从**自选表名称 ▾ → 上传列表…**选择文本文件。通过交易所区分同名代码的数据源。
