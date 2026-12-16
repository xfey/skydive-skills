---
name: cloudflare-ip-access
title: "IP 访问规则与帐户范围"
description: "将地址或自治系统操作应用于单个站点或整个帐户。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["IP 访问规则", "ASN", "允许"]
sources:
  - title: "Cloudflare Docs · Create an IP access rule"
    url: "https://developers.cloudflare.com/waf/tools/ip-access-rules/create/"
  - title: "Cloudflare Docs · IP Access rules actions"
    url: "https://developers.cloudflare.com/waf/tools/ip-access-rules/actions/"
---

# IP 访问规则与帐户范围

**域 → 安全性 → 安全规则 → 创建规则 → IP 访问规则**

将地址或自治系统操作应用于单个站点或整个帐户。

- 输入 IPv4、IPv6、支持的 CIDR 网段、如 `AS64500` 的自治系统号，或套餐允许该操作的国家或地区。

- 拒绝访问选“阻止”，验证浏览器选“托管质询”。需同时匹配主机、路径或方法时使用 WAF 自定义规则。

- 对 IP 或 ASN 选“允许”可能绕过自定义规则、速率限制和托管检查。按国家允许仍会保留托管 WAF 规则。

![192.0.2.8 → 此网站 → 单个域 / AS64500 → 帐户范围 → 所有域](./assets/diagram.svg)

- 明确选择“此网站”或“帐户中的所有网站”。在备注中写明范围和原因，再创建。

- 按地址筛选已有 IP 访问规则，新增前检查帐户级条目。被允许的流量可能不会出现在安全性事件中。
