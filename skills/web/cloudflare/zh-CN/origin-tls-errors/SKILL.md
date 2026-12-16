---
name: cloudflare-origin-tls-errors
title: "525 握手失败与 526 证书无效"
description: "区分回源 TLS 协商与严格模式下的证书验证。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["错误 525", "错误 526", "SNI"]
sources:
  - title: "Cloudflare Docs · Error 525"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/"
  - title: "Cloudflare Docs · Error 526"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/"
---

# 525 握手失败与 526 证书无效

**域 → SSL/TLS → 概述 → 加密模式**

区分回源 TLS 协商与严格模式下的证书验证。

- 浏览器通过 HTTPS 收到 Cloudflare 错误页，说明已到达边缘。即使边缘证书生效，仍需检查回源连接。

- **525 SSL 握手失败** 可出现在完全或完全（严格）模式。确认所选端口监听 TLS，证书装在对应虚拟主机。

- 核查 SNI 支持、兼容密码套件、源站 TLS 日志和 AOP 要求。在源站规则检查端口或 Host 覆盖。

![525 → TLS 协商 → 端口 · SNI · 套件 / 526 → 证书检查 → SAN · 日期 · 证书链](./assets/diagram.svg)

- **526 SSL 证书无效** 表示严格验证失败。将请求名称与 SAN 比对，检查有效期、撤销状态及中间证书是否缺失。

- 安装完整可信证书链或匹配的“SSL/TLS → 源服务器”Origin CA 证书和私钥。修复后保留严格验证。普通完全模式可能掩盖问题。
