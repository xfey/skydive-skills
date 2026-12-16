---
name: cloudflare-proxy-status
title: "橙云代理与灰云仅 DNS"
description: "按主机协议和验证方式选择代理或直接解析。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["已代理", "仅 DNS", "橙云"]
sources:
  - title: "Cloudflare Docs · Proxy status"
    url: "https://developers.cloudflare.com/dns/proxy-status/"
  - title: "Cloudflare Docs · Time to Live (TTL)"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/"
---

# 橙云代理与灰云仅 DNS

**域 → DNS → 记录 → 编辑 → 代理状态**

按主机协议和验证方式选择代理或直接解析。

- **A**、**AAAA** 和 **CNAME** 的橙云“已代理”返回 Cloudflare 地址。受支持端口上的 HTTP(S) 会经过边缘 TLS、WAF、规则及缓存。

- 灰云“仅 DNS”会公开实际解析结果。普通 SSH、FTP、SMTP、IMAP 和 POP 主机应选灰云。MX 要指向仅 DNS 的邮件主机。

- GitHub Pages 等平台首次验证若要求原始应答，先设灰云。ACME DNS-01 发布 TXT，或使用可见的委派 CNAME。

![橙云 · HTTPS → Cloudflare WAF → 网站源站 / 灰云 · SMTP → DNS 应答 → 邮件服务器](./assets/diagram.svg)

- 只要 `/.well-known/acme-challenge/` 能原样到达验证服务，HTTP-01 也能经代理完成。切换前先排查重定向和质询。

- 同名 A/AAAA 中只要有一条已代理，整组都会被代理。还要沿 CNAME 链检查。指向相同 IP 的灰云主机可能暴露源站。
