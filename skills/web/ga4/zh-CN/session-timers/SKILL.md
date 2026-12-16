---
name: ga4-session-timers
title: "会话超时与感兴趣的会话计时器"
description: "区分触发新会话的闲置间隔和判定互动的时间门槛。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "配置代码设置", "调整会话超时设置", "session_start", "engagement_time_msec"]
sources:
  - title: "配置 Google 代码设置"
    url: "https://support.google.com/analytics/answer/12131703?hl=zh-Hans"
  - title: "会话"
    url: "https://support.google.com/analytics/answer/12798876?hl=zh-Hans"
  - title: "感兴趣的会话占比和跳出率"
    url: "https://support.google.com/analytics/answer/12195621?hl=zh-Hans"
---

# 会话超时与感兴趣的会话计时器

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 配置代码设置 → 全部显示 → 调整会话超时设置**

1. 打开网站数据流的 Google 代码设置。**调整会话超时设置**按小时和分钟指定闲置时长，超时后再次互动会开始新会话。

2. 默认为 30 分钟，最长可设为 7 小时 55 分钟。暂停 40 分钟会拆成两次会话，若设置为 60 分钟则仍属同一次。持续活动可以延长会话。

3. 单独用**调整感兴趣的会话的计时器**设置秒数。默认时间条件为超过 10 秒。

![无活动 → 默认 30 分钟 → 下次开启新会话 · 互动时间 → 超过 10 秒 → 感兴趣的会话 · 其他判据 → 关键事件或两次浏览 → 感兴趣的会话](./assets/session-timers.svg)

4. 即使未达到时间门槛，触发关键事件或至少两次网页或屏幕浏览也会计入感兴趣的会话。调高计时器保留这两项判据。

5. 点**保存**。在**报告 → 流量获取 → 流量获取情况**对照会话数和感兴趣的会话数。后者除以前者即感兴趣的会话占比。
