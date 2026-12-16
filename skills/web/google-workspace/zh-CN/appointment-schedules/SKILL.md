---
name: gws-appointment-schedules
title: "预约时间表、缓冲时间与每日上限"
description: "设置可预约窗口、最短提前量、特殊日期和相邻预约间隔。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 日历", "预约时间表", "缓冲时间"]
sources:
  - title: "创建预约安排"
    url: "https://support.google.com/calendar/answer/10729749?hl=zh-Hans"
  - title: "了解 Google 日历中的预约安排"
    url: "https://support.google.com/calendar/answer/11608416?hl=zh-Hans"
---

# 预约时间表、缓冲时间与每日上限

**Google 日历 → 创建 → 预约安排**

- 输入预约时间表标题，知道预约链接的人都能看到。非常规时长可选“预约时长 → 自定义”。

- 在“常规空闲状态”中选择时区和每周时段。用“在这一天添加其他时间段”将休息前后的时段分开。

- 在“预约时限”设置最远可提前天数和最短提前时间。默认至少提前 4 小时，可能使当天的空档不显示。

![09:00–09:30 → 预约 · 09:30–09:45 → 缓冲 · 09:45–10:15 → 下一可用时段](./assets/diagram.svg)

- 通过“调整的空闲状况”替换指定日期的时段或设为没空。每周重复规律保持不变。

- 在“已预订预约设置”下设“缓冲时间”和“每天的预约量上限”。达到上限后，即使仍有空档也不能继续预约。

- 选择日历并点“下一步”。设置地点、说明和表单后点“保存”，打开预约页面查看可用时段。部分控件需要符合条件的订阅。
