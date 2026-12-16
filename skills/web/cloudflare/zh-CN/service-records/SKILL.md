---
name: cloudflare-service-records
title: "MX、TXT、SRV 与 CAA 字段"
description: "发布邮件交换器、验证文本、服务端口和证书颁发限制。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["MX", "TXT", "SRV", "CAA"]
sources:
  - title: "Cloudflare Docs · DNS record types"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/"
  - title: "Cloudflare Docs · Set up email records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/"
---

# MX、TXT、SRV 与 CAA 字段

**域 → DNS → 记录 → 添加记录 → 类型**

发布邮件交换器、验证文本、服务端口和证书颁发限制。

- 根域 `@` 的 **MX** 指向有独立“仅 DNS”A/AAAA 的邮件服务器主机名。优先级数值越小越优先，如 10 先于 20。交换器应使用正式主机名。

- **TXT** 区分“名称”和“内容”。在服务商指定的名称（常为 `@` 或 `_acme-challenge`）下原样粘贴令牌，保留其他 TXT。

- **SRV** 的名称由服务、协议及域名组成，如 `_sip._tcp.example.com`。目标填服务器名，端口填监听值，如 5060。

![MX 10 → mail.example.com → A / AAAA / _sip._tcp → SRV 10 3 5060 → sip.example.com](./assets/diagram.svg)

- SRV 先选优先级数值最低的一组。组内权重 3 和 1 的选择概率约为 75% 和 25%。这些记录类型均无橙云开关。

- **CAA** 标志通常填 `0`。用 `issue` 指定授权 CA，用 `issuewild` 单独限制通配符证书。边缘与源站续签所需的 CA 都要放行。
