---
name: cloudflare-origin-rules
title: "回源 DNS、Host、SNI 与目标端口"
description: "分别指定回源网络端点、虚拟主机与 TLS 名称。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["源站规则", "Host", "SNI", "Resolve Override"]
sources:
  - title: "Cloudflare Docs · Origin Rules"
    url: "https://developers.cloudflare.com/rules/origin-rules/"
  - title: "Cloudflare Docs · Origin Rules settings"
    url: "https://developers.cloudflare.com/rules/origin-rules/features/"
---

# 回源 DNS、Host、SNI 与目标端口

**域 → 规则 → 概述 → 创建规则 → 源站规则**

分别指定回源网络端点、虚拟主机与 TLS 名称。

- 匹配已代理主机和路径，例如 `http.host eq "example.com" and starts_with(http.request.uri.path, "/api/")`。

- 所有套餐均可用“目标端口 → 重写为”将请求送至 8443。目标端口范围为 1 至 65535。监听服务需支持 SSL/TLS 所选协议。公开 URL 保持不变。

- 企业版的 DNS 记录覆盖（Resolve Override）指定帐户内用于解析的主机名。外部目标可先用受控 CNAME 指向上游。

![解析覆盖 → backend.example.com → IP :8443 / Host 覆盖 → app.example.com → SNI + HTTP Host](./assets/diagram.svg)

- Host 标头决定 HTTP 虚拟主机。改变 Host 也改变 TLS SNI，除非另行覆盖 SNI。两项均需企业版。SNI 覆盖值须为同帐户下的主机名。

- 按最终 TLS 名称核对证书，并在源站日志确认 Host 和端口。即使 IP 正确，也可能落到默认虚拟主机。
