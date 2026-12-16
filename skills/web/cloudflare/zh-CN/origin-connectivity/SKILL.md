---
name: cloudflare-origin-connectivity
title: "521 拒绝、522 超时与 523 源站不可达"
description: "在更改 DNS 或 SSL 前定位连接失败阶段。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["错误 521", "错误 522", "错误 523"]
sources:
  - title: "Cloudflare Docs · Error 521"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-521/"
  - title: "Cloudflare Docs · Error 522"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/"
  - title: "Cloudflare Docs · Error 523"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-523/"
---

# 521 拒绝、522 超时与 523 源站不可达

**域 → 分析 → 源站 → 按主机名筛选**

在更改 DNS 或 SSL 前定位连接失败阶段。

- 记录完整 URL、UTC 时间和 Ray ID。对照主机面板、DNS 记录及“规则 → 概述”中的源站规则，检查目标覆盖。

- **521 网站服务器宕机** 表示连接被拒。确认所选回源端口有服务监听，灵活模式常用 80，完全模式的 HTTPS 常用 443。

- **522 连接超时** 表示连接响应不及时或初始数据停滞。检查负载、丢包、连接限制及当前 Cloudflare 网段是否获准。

![521 → 连接被拒 · 522 → 连接超时 · 523 → 路由不可达](./assets/diagram.svg)

- **523 源站不可达** 指向路由故障。核对配置 IP 和上游网络路由。间歇性故障需逐个比对地址。

- 按时间对照主机防火墙及网络日志。连接失败时 HTTP 访问日志可能没有记录。已连接但 HTTP 返回慢则考虑 524。
