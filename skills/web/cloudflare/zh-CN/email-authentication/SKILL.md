---
name: cloudflare-email-authentication
title: "SPF、DKIM 与 DMARC 记录检查"
description: "用电子邮件安全向导和 DNS 编辑器核对发件域及身份验证。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["SPF", "DKIM", "DMARC"]
sources:
  - title: "Cloudflare Docs · Security records"
    url: "https://developers.cloudflare.com/dmarc-management/security-records/"
  - title: "Cloudflare Docs · Set up email records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/"
---

# SPF、DKIM 与 DMARC 记录检查

**域 → 电子邮件 → DMARC 管理 → 电子邮件记录概述 → 查看记录**

用电子邮件安全向导和 DNS 编辑器核对发件域及身份验证。

- 旧版可从“DNS → 记录”打开“电子邮件安全向导”。应用建议前查看已有记录，手动录入用“添加记录”。

- 每个发件名称只保留一条 SPF TXT。把各服务商的授权合并到同一条 `v=spf1` 中，放在末尾 `~all` 或 `-all` 之前。触发 DNS 查询的机制及修饰符上限为十。

- 在 `selector._domainkey` 发布服务商的 DKIM 公钥 TXT 或仅 DNS 的 CNAME。选择器须匹配，签名私钥留在发件端。

![SPF 通过 → 信封域对齐 → DMARC 通过 / DKIM 通过 → 签名域对齐 → DMARC 通过](./assets/diagram.svg)

- 在 `_dmarc` 先发布 TXT `v=DMARC1; p=none; rua=mailto:reports@example.com`，替换成实际报告地址。检查汇总来源后再考虑隔离或拒收。

- SPF 信封域或 DKIM 签名域任一验证通过且与可见 From 域对齐，DMARC 即可通过。MX 另行控制入站投递。
