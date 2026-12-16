---
name: audacity-selection-snap
title: "选区时间与吸附网格"
description: "输入精确端点，按中心定位固定时长，或让片段边缘吸附到时间网格。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择工具栏", "吸附工具栏", "吸附"]
sources:
  - title: "Audacity Manual · Selection Toolbar"
    url: "https://manual.audacityteam.org/man/selection_toolbar.html"
  - title: "Audacity Manual · Snapping Toolbar"
    url: "https://manual.audacityteam.org/man/snapping_toolbar.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 选区时间与吸附网格

选区读数和拖动网格各有自己的精度。48 kHz 下 1 ms 跨越 48 个采样点。

1. 在 `视图 > 工具栏 > 选择工具栏` 点齿轮，选 `选区的起点和终点`，分别输入两端位置。

2. 用 `选区的起点和长度` 从起点向后取段，或用 `选区的长度和终点` 从终点倒推。

3. 用 `选区的长度和中心`，长度填 2 秒、中心填 5 秒即选中 4–6 秒。精确计数时将字段格式切成采样点。

![两个端点 4 → 6 s，中心与跨度 5 s ± 1 s，就近吸附到整秒 5.8 → 6 s](./assets/diagram.svg)

4. 用 ↑/↓ 调整当前数位。即使关闭吸附，键入的边界仍受字段精度限制。

5. 在 `吸附工具栏` 勾选 `吸附` 并选网格。拖选时两端都吸附。抓住片段顶栏左半或右半，分别让左端或右端吸附。
