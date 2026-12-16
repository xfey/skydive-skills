---
name: tradingview-object-tree
title: "对象树分组、锁定与显示层级"
description: "建立嵌套绘图组，调整图形与曲线的前后顺序。"
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象树", "绘图组", "视觉顺序"]
sources:
  - title: "TradingView · 如何创建嵌套绘图组？"
    url: "https://cn.tradingview.com/support/solutions/43000795451/"
  - title: "TradingView · 如何更改指标，绘图和蜡烛图的视觉顺序/层次？"
    url: "https://cn.tradingview.com/support/solutions/43000474299/"
  - title: "TradingView · 如何恢复隐藏的图形/指标/图表？"
    url: "https://cn.tradingview.com/support/solutions/43000484389/"
---

# 对象树分组、锁定与显示层级

**右侧工具栏 → 对象树和数据窗口 → 对象树**。展开活动窗格查找其中的绘图、序列和指标。

- 按住 `⌘` 点击（`Ctrl` 加点击）多选不连续绘图，按住 `Shift` 点击选择连续范围。选择**创建绘图组**。

- 重命名文件夹，将其他绘图拖到组标题上。拖入另一组可形成嵌套，并继承上级的同步模式。

![对象树 — 多选 · 绘图组 — 隐藏 · 锁定 · 视觉顺序 — 前后层级](./assets/controls.svg)

- 用组旁的眼睛或挂锁批量隐藏或锁定成员。折叠文件夹只会收起树中的列表。

- 在同一窗格内调整行次序，或右键对象选择**视觉顺序 → 置于顶层 / 置于底层**改变遮挡关系。

- 需要保留对象时，将成员移出或取消编组。删除上级组会一并删除其中的嵌套绘图。
