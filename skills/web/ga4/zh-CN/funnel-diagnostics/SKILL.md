---
name: ga4-funnel-diagnostics
title: "趋势漏斗、所用时间与后续操作"
description: "按日期定位流失，查看用户完成每一步后的操作。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "标签设置", "可视化"]
sources:
  - title: "漏斗探索"
    url: "https://support.google.com/analytics/answer/9327974?hl=zh-Hans"
---

# 趋势漏斗、所用时间与后续操作

**探索 → 漏斗探索 → 标签设置 → 可视化**

1. 先定义有顺序的**步骤**。用**标准漏斗**看人数。封闭漏斗从 100 到 60 再到 30 人，第二次流失的分母是 60。

2. 选**趋势漏斗**，在图表上方单选一个步骤，定位其人数变化的时间。

3. 在**细分**中添加设备类别。即使中途换设备，用户仍按首次符合条件时的值分组。

![到达 A → 100 人 → 起始基数 · 到达 B → 60 人 → 流失 40% · 到达 C → 30 人 → 流失 50%](./assets/funnel-diagnostics.svg)

4. 开启**显示所用时间**。平均间隔仅以到达当前步骤的人计算，在此之前流失者不贡献时长。

5. **后续操作**选事件名称，悬停在柱形上查看前五项。若用网页标题，没有后续操作也可能只是标题没变。
