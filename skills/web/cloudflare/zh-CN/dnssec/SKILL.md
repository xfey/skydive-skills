---
name: cloudflare-dnssec
title: "DNSSEC 签名与注册商 DS 记录"
description: "将已签名区域接入父区信任链，并按顺序撤销委派数据。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["DNSSEC", "DS", "DNSKEY"]
sources:
  - title: "Cloudflare Docs · DNSSEC"
    url: "https://developers.cloudflare.com/dns/dnssec/"
  - title: "Cloudflare Docs · DNSSEC states"
    url: "https://developers.cloudflare.com/dns/dnssec/dnssec-states/"
---

# DNSSEC 签名与注册商 DS 记录

**域 → DNS → 设置 → DNSSEC → 启用 DNSSEC**

将已签名区域接入父区信任链，并按顺序撤销委派数据。

- 分配的名称服务器成为权威服务器后启用签名。可在 DNSSEC 卡片重新打开“DS 记录”查看参数。

- 使用外部注册商时打开其 DNSSEC 面板，逐项复制密钥标签、算法、摘要类型和摘要，无需转换摘要。

- 本域 DS 要通过注册商提交至父区。在本区域内添加 DS 用于委派签名子域。Cloudflare Registrar 自动处理父区步骤。

![注册商 DS → DNSKEY → 已签名记录集 / 删除 DS → 等 DS TTL 到期 → 停止签名](./assets/diagram.svg)

- 父区发布匹配的 DS 前状态可能保持“待处理”。若验证解析器返回 `SERVFAIL`，比对父区标签、摘要与卡片值。

- 停用签名或更换服务商前，先删除父区 DS 并等待其 TTL 到期。在此期间保留旧密钥签名。
