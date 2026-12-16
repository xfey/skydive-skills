---
name: macos-shortcuts-date-format
title: "用 ICU 自定义模式格式化日期"
description: "区分月份和分钟、日历年和周年，并插入固定分隔字符。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["格式化日期", "自定义", "格式化字符串", "ICU"]
sources:
  - title: "自定义日期格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd8d9b19184/7.0/mac/26"
  - title: "日期和时间格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfbad418ca/7.0/mac/26"
  - title: "技术标准 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfd459e13d/7.0/mac/26"
---

# 用 ICU 自定义模式格式化日期

区分月份和分钟、日历年和周年，并插入固定分隔字符。

1. 添加**格式化日期**，指定日期并展开卡片。将**日期格式**或**时间格式**设为**无**即可省略相应部分。

2. 选`日期格式 > 自定义`以显示**格式化字符串**。“快捷指令”采用 ICU 也使用的 Unicode TR35 日期模式。

3. 用 `yyyy-MM-dd` 表示日历年、月和日。大写 `YYYY` 表示按周计算的年份，在跨年时可能不同。

![日期格式 — 自定义 → 格式化字符串 — yyyy-MM-dd'T'HH:mm → 文本 — 2026-04-09T08:05](./assets/diagram.svg)

4. 24 小时制使用 `HH:mm:ss`，小写 `mm` 代表分钟。需要上下午标记的 12 小时制用 `hh:mm a`。

5. 在 `yyyy-MM-dd'T'HH:mm:ssXXX` 中为固定字母加单引号。`XXX` 输出时区偏移。仅写固定字符 Z 不会把本地日期转换为 UTC。
