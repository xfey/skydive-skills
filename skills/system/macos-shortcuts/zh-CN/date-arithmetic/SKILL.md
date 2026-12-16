---
name: macos-shortcuts-date-arithmetic
title: "调整日期与获取日期之间的时间"
description: "按日历偏移日期、计算间隔，并在格式化前转换 Unix 时间戳。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["调整日期", "获取日期之间的时间", "UNIX 时间"]
sources:
  - title: "格式化日期时间戳 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfb33b0e17/7.0/mac/26"
  - title: "关于日期和时间格式化 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd71b0ac246/mac"
  - title: "自定义日期格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd8d9b19184/7.0/mac/26"
---

# 调整日期与获取日期之间的时间

按日历偏移日期、计算间隔，并在格式化前转换 Unix 时间戳。

1. 搜索**调整日期**。选取加或减，设置数量和单位，再选择**当前日期**等日期记号。

2. 比较日历日期前，使用取当天开始时间的选项消除时刻差异。增加一天可能跨越夏令时切换点。

3. 在**获取日期之间的时间**中指定两个日期记号并选择输出单位。计算实际经过的时长时可选秒或分钟。

![日期 — 1970-01-01 UTC → 调整日期 — + 3600 秒 → 格式化日期 — 01:00 UTC](./assets/diagram.svg)

4. 对 Unix 秒数，将**日期**设为 `1970-01-01 00:00:00 UTC`，再按秒加上时间戳。毫秒时间戳需先除以 1000。

5. 最后使用**格式化日期**。调整后的日期仍可计算，格式化的结果是按所选地区生成的文本。
