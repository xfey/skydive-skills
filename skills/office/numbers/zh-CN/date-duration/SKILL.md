---
name: numbers-date-duration
title: "日期、时间与持续时间运算"
description: "计算跨午夜的时间差，为持续时间设定统一单位。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["日期与时间", "持续时间", "自定义单位"]
sources:
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
---

# 日期、时间与持续时间运算

计算跨午夜的时间差，为持续时间设定统一单位。

1. 对时间点选取`格式 > 单元格 > 数据格式 > 日期与时间`。分别设置**日期**和**时间**。选择**无**会隐藏对应部分并保留数值。

2. 按 ⌃⇧⌘D 插入当前日期，按 ⌃⇧⌘T 插入当前时间。单独输入时刻会补入当天日期。计算跨夜间隔时，两端都应包含日期，使结束时刻落在次日。

3. 用 `=B2-A2` 求经过的时间，结果选用**持续时间**。把持续时间加回 A2 即可得到结束时间点。

![开始 → 03-04 → 23:30 · 结束 → 03-05 → 01:00 · B2 − A2 → 1 小时 30 分 → 90 分钟](./assets/diagram.svg)

4. 在**自动单位**下调整**样式**以显示或隐藏单位标签。在**自定义单位**下点按选择器两端，设定显示的最大与最小单位。

5. 可选范围从周到毫秒。只选择分钟，1 小时 30 分就会显示为 90 分钟。存储的更小单位仍参与计算。
