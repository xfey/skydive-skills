---
name: tradingview-pine-editor
title: "Pine 编辑器版本、图表更新与日志"
description: "管理脚本版本，更新图表实例，从日志跳转到对应K线。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["Pine 编辑器", "版本历史", "Pine 日志"]
sources:
  - title: "TradingView · 如何使用Pine编辑器"
    url: "https://cn.tradingview.com/support/solutions/43000763320/"
  - title: "TradingView · 我想了解更多关于Pine日志的信息"
    url: "https://cn.tradingview.com/support/solutions/43000710876/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# Pine 编辑器版本、图表更新与日志

**右侧工具栏 → Pine → Pine 编辑器**。拖动浮动面板、停靠到右侧，或选择**移动到底部**横向编辑。

- 点击脚本名 → **打开脚本**选择已保存文件。使用**创建副本**可从有权查看的源码生成独立可编辑文件。

- 编辑器获得焦点后用**保存脚本 / 保存版本** `⌘S`（`Ctrl+S`）。首次保存时命名，之后通过**版本历史**查看旧版本。

![Pine 编辑器 — 停靠 · 分离 · 版本历史 — 保存 · 副本 · Pine 日志 — 时间 → K线](./assets/controls.svg)

- **添加到图表**或**在图表上更新** `⌘Enter`（`Ctrl+Enter`）应用当前脚本。图表未更新时查看编辑器诊断信息。

- 为输出日志的脚本打开**… → Pine 日志**。下拉选择脚本，按起始日期、级别或文本过滤。

- 悬停日志行可跳到源码或对应K线。历史时间戳使用K线开盘时间，实时消息使用事件发生时间。
