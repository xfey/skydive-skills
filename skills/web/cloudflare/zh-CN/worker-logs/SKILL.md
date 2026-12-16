---
name: cloudflare-worker-logs
title: "实时日志跟踪与 Worker 调用记录"
description: "跟踪新调用，区分实时事件与持久日志。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers Logs", "实时", "Tail"]
sources:
  - title: "Cloudflare Docs · Real-time logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/real-time-logs/"
  - title: "Cloudflare Docs · Workers Logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/workers-logs/"
---

# 实时日志跟踪与 Worker 调用记录

**Workers 和 Pages → Worker → 日志 → 实时**

跟踪新调用，区分实时事件与持久日志。

- 复现请求前打开实时视图。连接期间只跟踪新调用。选择受影响路由实际绑定的 Worker。

- 发起一次请求或等待定时事件。按时间戳、URL 或触发器匹配，检查调用结果、异常及应用日志。

- 返回 HTTP 500 也可能是应用主动响应。先区分响应状态、未捕获异常及 CPU 超限，再判断是否需要更改路由。

![新请求 → 实时跟踪 → 当前会话 / 历史请求 → Workers Logs → 保留期内](./assets/diagram.svg)

- 查询历史请求时打开可观测性，查看 Workers Logs 采集、采样及时间范围。开启保存无法补回过去未采集的事件。

- 高流量可能触发实时采样。若缺少事件，检查环境、路由优先级及调用前是否被边缘规则阻止。
