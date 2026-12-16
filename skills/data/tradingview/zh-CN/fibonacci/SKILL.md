---
name: tradingview-fibonacci
title: "斐波那契回撤与趋势扩展"
description: "用两点或三点定位，在常规或对数坐标上计算自定义层级。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["斐波那契回撤", "斐波那契趋势扩展", "对数坐标"]
sources:
  - title: "TradingView · 斐波拉契回撤"
    url: "https://cn.tradingview.com/support/solutions/43000518158/"
  - title: "TradingView · 斐波那契趋势扩展(Trend-Based Fib Extension)"
    url: "https://cn.tradingview.com/support/solutions/43000518137/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 斐波那契回撤与趋势扩展

**左侧工具栏 → 江恩和斐波那契工具 → 斐波那契回撤** `⌥F`（`Alt+F`）。选择两个端点定义参考区间。

- 查看 0 和 1 标签确定层级方向。**反向**可调换层级方向并保留绘图位置。

- **斐波那契趋势扩展**以前两点 A、B 确定参考位移，第三点 C 为新起点。层级 1 从 C 投射完整位移。

![斐波那契回撤 — 两个锚点 · 趋势扩展 — 三个锚点 · 对数层级 — 100 → 200 → 400](./assets/controls.svg)

- 双击 → **样式**。勾选一行，输入 `0.5` 代表 50%，`1.25` 代表 125%，再设置线色与价格标签。

- 切换**对数**（对数坐标） `⌥L`（`Alt+L`），启用**基于对数坐标的斐波那契水平**。100 与 400 的中点由线性的 250 变为 200。

- 选择**绘图模板 → 另存为…**保留自定义层级，在同类绘图上可再次调用。
