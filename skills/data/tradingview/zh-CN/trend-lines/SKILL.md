---
name: tradingview-trend-lines
title: "趋势线、射线与约束克隆"
description: "控制端点延伸、角度约束与平行副本。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["趋势线", "射线", "延长线"]
sources:
  - title: "TradingView · 趋势线"
    url: "https://cn.tradingview.com/support/solutions/43000518095/"
  - title: "TradingView · 射线（Ray）"
    url: "https://cn.tradingview.com/support/solutions/43000518113/"
  - title: "TradingView · 键盘快捷键"
    url: "https://cn.tradingview.com/support/shortcuts/"
---

# 趋势线、射线与约束克隆

**左侧工具栏 → 趋势工具 → 线 → 趋势线** `⌥T`（`Alt+T`）。依次点击起点和终点。拖动一个端点可绕另一个端点转动。

- 放置第二点时按住 `Shift` 约束为水平或 45° 方向。坐标比例变化会影响屏幕上的角度。

- **射线**从第一点出发并穿过第二点。**延长线**向两个端点外侧延伸。

![趋势线 — 两端固定 · 射线 — 单向延伸 · 延长线 — 双向延伸](./assets/controls.svg)

- `⌥H`（`Alt+H`）绘制水平线，`⌥J`（`Alt+J`）绘制水平射线，`⌥V`（`Alt+V`）绘制垂直线。

- 拖动主体平移两端。按住 `⌘` 拖动主体（`Ctrl` 加拖动）创建平行副本。移动时按住 `Shift` 可限制移动方向。

- 双击 → **坐标**输入端点价格和K线位置。在**样式 → 统计**中显示K线数、价格范围或角度。
