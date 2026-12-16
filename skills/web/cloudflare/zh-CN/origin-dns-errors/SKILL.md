---
name: cloudflare-origin-dns-errors
title: "1000 禁止的 IP 与 1016 源站 DNS 错误"
description: "区分禁止使用的源站端点与无法解析的上游主机名。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["错误 1000", "错误 1016", "Origin DNS"]
sources:
  - title: "Cloudflare Docs · Error 1000"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1000/"
  - title: "Cloudflare Docs · Error 1016"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1016/"
---

# 1000 禁止的 IP 与 1016 源站 DNS 错误

**域 → DNS → 记录 → 搜索主机名 → 编辑**

区分禁止使用的源站端点与无法解析的上游主机名。

- 记录 Cloudflare 错误页正文中的编号、主机名、Ray ID 和时间。已代理记录公开查询返回边缘 IP，需查看面板中的“内容”。

- **1000 — DNS 指向禁止的 IP** 常见原因是把公开解析的 Cloudflare 边缘 IP 写入 A 记录。对照主机商提供的真实源站地址核对 A/AAAA。

- 检查负载均衡目标和反向代理配置是否把流量送回相同的代理主机。修正端点或循环，保留预期代理防护。

![1000 → 禁止的 IP → 核对源站地址 / 1016 → 名称无法解析 → 追踪 CNAME](./assets/diagram.svg)

- **1016 — 源站 DNS 错误** 表示 Cloudflare 无法解析上游名称。顺着 CNAME 查到可用地址，检查服务商目标是否已删除、拼写错误或末端缺失 A/AAAA。

- 若 DNS 正确，检查源站规则中的 DNS 覆盖、负载均衡回退池和 SaaS 回退源。更正实际目标后复测原主机名。
