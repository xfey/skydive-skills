---
name: cloudflare-rate-limiting
title: "速率计数、周期与缓解时长"
description: "区分计入阈值的请求和触发限制操作的请求。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["速率限制", "计数表达式", "周期"]
sources:
  - title: "Cloudflare Docs · Create a rate limiting rule in the dashboard"
    url: "https://developers.cloudflare.com/waf/rate-limiting-rules/create-zone-dashboard/"
  - title: "Cloudflare Docs · Rate limiting parameters"
    url: "https://developers.cloudflare.com/waf/rate-limiting-rules/parameters/"
---

# 速率计数、周期与缓解时长

**域 → 安全性 → 安全规则 → 创建规则 → 速率限制规则**

区分计入阈值的请求和触发限制操作的请求。

- 限定缓解范围，如 `http.request.method eq "POST" and http.request.uri.path eq "/login"`。若缓存请求也需计数，勾选同时对缓存资产应用限制。

- 在“具有相同特征”选择 IP 或其他可用键。每个组合单独计数，同一 NAT 后的用户可能共用一个 IP 计数器。

- 默认按匹配条件计数。套餐支持时可启用自定义计数表达式，只统计失败。重复端点条件，再加 `http.response.code eq 401`。

![POST /login → 401 · 计数 +1 → 20 / 10 s / 同一客户端 → 超过阈值 → 限时阻止](./assets/diagram.svg)

- 设置请求数和统计周期，例如支持时设为 10 秒内超过 20 次。计数分布在不同节点，执行可能延迟，因此并非精确配额。

- 选阻止或支持的质询。持续时间（缓解超时）独立于统计窗口，决定操作持续多久。检查 429 响应及安全性事件。
