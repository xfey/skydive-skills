---
name: cloudflare-waf-custom-rules
title: "WAF 自定义表达式与操作"
description: "组合请求特征，选择阻止、浏览器质询或限定范围的跳过操作。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["WAF", "自定义规则", "托管质询"]
sources:
  - title: "Cloudflare Docs · Create a custom rule in the dashboard"
    url: "https://developers.cloudflare.com/waf/custom-rules/create-dashboard/"
  - title: "Cloudflare Docs · Actions"
    url: "https://developers.cloudflare.com/ruleset-engine/rules-language/actions/"
  - title: "Cloudflare Docs · Available skip options"
    url: "https://developers.cloudflare.com/waf/custom-rules/skip/options/"
---

# WAF 自定义表达式与操作

**域 → 安全性 → 安全规则 → 创建规则 → 自定义规则**

组合请求特征，选择阻止、浏览器质询或限定范围的跳过操作。

- 旧版入口为“安全性 → WAF → 自定义规则”。选“编辑表达式”，特定端点可用 `http.host eq "example.com" and http.request.uri.path eq "/login"`。

- 网段用 `ip.src in {192.0.2.0/24}`，国家用 `ip.src.country eq "DE"`，自治系统号用 `ip.src.asnum eq 64500`。先给备选条件分组再限定路径。

- 用 `lower(http.user_agent) contains "crawler"` 忽略大小写。User-Agent 由客户端声明，选择终止请求的“阻止”前应结合其他信号。

![筛选命中 → 阻止 → 请求结束 / 筛选命中 → 指定跳过范围 → 其余检查继续](./assets/diagram.svg)

- “托管质询”动态选择检查。“交互式质询”要求用户操作。“非交互式质询”（JS Challenge）依赖浏览器执行。API 客户端可能均无法通过。

- “跳过”只影响选中的剩余规则或产品。放在对应检查前，保留日志。部署后在“安全性 → 分析 → 事件”核对规则 ID。
