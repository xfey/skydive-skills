---
name: raycast-dates-timezones
title: "计算日期间隔与跨时区时间"
description: "用城市时间、工作日计数和明确的时区来解释相对日期。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Calculator", "Time Zones", "Dates", "Workdays", "搜索计算"]
sources:
  - title: "Calculator · Raycast Manual"
    url: "https://manual.raycast.com/calculator"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# 计算日期间隔与跨时区时间

用城市时间、工作日计数和明确的时区来解释相对日期。

1. 在 **Root Search** 输入 `days until Dec 31` 查看倒计时。输入 `monday in 3 weeks` 得到具体日期。

2. 对比 `days left in this month` 和 `workdays left in this month`。后者只计周一到周五，遇到法定节假日仍会计入。

3. 在 **Calculator** 中，`August 5 + 5` 默认加天数，`3:45pm + 5` 默认加小时。`8am to 4pm` 可算时长。

![days until Dec 31 → 计算剩余自然日 · 8am to 4pm → 相隔 8 小时 · 3pm EST in Tokyo → 注意是否已到次日](./assets/diagram.svg)

4. 输入 `3pm EST in Tokyo` 换算美国东部标准时间。跨过午夜时要留意结果中的日期。

5. 若要按当地作息换算，用 `3pm New York in Tokyo` 这类城市名，让时差随夏令时变化。`time in Tokyo` 查看当地当前时间。

6. 按 `⌘↩` 把结果粘贴到原 App。要同时保留查询原文与答案，按 `⌥⇧⌘C`。
