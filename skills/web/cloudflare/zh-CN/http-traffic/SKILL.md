---
name: cloudflare-http-traffic
title: "流量分析与源站对照"
description: "在同一时间范围比较请求、带宽、缓存行为和响应码。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["分析", "HTTP 流量", "状态码"]
sources:
  - title: "Cloudflare Docs · Zone Analytics"
    url: "https://developers.cloudflare.com/analytics/account-and-zone-analytics/zone-analytics/"
  - title: "Cloudflare Docs · Status codes"
    url: "https://developers.cloudflare.com/analytics/account-and-zone-analytics/status-codes/"
---

# 流量分析与源站对照

**域 → 分析 → 流量（HTTP 流量）**

在同一时间范围比较请求、带宽、缓存行为和响应码。

- 选择覆盖变更的时间段，与相同时长的基线对照。新版分析跨页签共享筛选器。旧版入口为“分析和日志 → HTTP 流量”。

- 请求数包含机器人与资源请求。带宽衡量传输数据量。唯一访客数为估算值。加载一个页面可能发出多个请求。

- 按可用选项添加主机、路径和响应状态筛选。分开 `www` 和根域，再在缓存与源站页签对照同一批流量。

![缓存命中 → 边缘 200 → 无回源请求 / 缓存未命中 → 源站 200 → 边缘 200](./assets/diagram.svg)

- 边缘状态反映访客收到的响应。源站状态要求上游实际返回响应。缓存命中或边缘拦截可能没有源站状态。

- 403 激增时用相同时间和主机打开“安全性 → 分析 → 事件”。跨视图比较数量前查看采样及套餐限制。
