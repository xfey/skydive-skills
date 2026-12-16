---
name: cloudflare-cron-triggers
title: "Cron 触发器与定时事件"
description: "按 UTC 调度已部署的处理程序并查看执行记录。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers", "Cron 触发器", "UTC"]
sources:
  - title: "Cloudflare Docs · Cron Triggers"
    url: "https://developers.cloudflare.com/workers/configuration/cron-triggers/"
  - title: "Cloudflare Docs · Real-time logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/real-time-logs/"
---

# Cron 触发器与定时事件

**Workers 和 Pages → Worker → 设置 → 触发器 → Cron 触发器**

按 UTC 调度已部署的处理程序并查看执行记录。

- 为具有定时处理程序的 Worker 选择添加。Cron 直接派发定时事件。仅有公开 HTTP 路由无法接收此事件。

- 使用调度控件或五字段表达式。从左到右依次为分钟、小时、日、月和星期。

- `*/15 * * * *` 在每小时 00、15、30、45 分运行。`0 1 * * MON-FRI` 在工作日 UTC 01:00 运行，即北京和新加坡时间 09:00。

![UTC · 01:00 → +08:00 → 当地 09:00 / */15 → 00 · 15 · 30 · 45 → 每小时 4 次](./assets/diagram.svg)

- 保存触发器。变更传播最长约需 15 分钟。检查现有表达式是否重叠，目标时区有夏令时时还需换算。

- 打开“设置 → 触发事件 → 查看事件”，比较计划时间、表达式和结果。下一次运行时用“日志 → 实时”查看处理异常。
