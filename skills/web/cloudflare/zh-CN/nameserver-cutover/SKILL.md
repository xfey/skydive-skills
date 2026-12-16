---
name: cloudflare-nameserver-cutover
title: "添加站点与切换名称服务器"
description: "将权威 DNS 迁至 Cloudflare，保留网站和邮件解析。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["名称服务器", "DNS", "添加站点"]
sources:
  - title: "Cloudflare Docs · Onboard a domain"
    url: "https://developers.cloudflare.com/fundamentals/manage-domains/add-site/"
  - title: "Cloudflare Docs · Set up a primary zone (Full setup)"
    url: "https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/"
---

# 添加站点与切换名称服务器

**帐户主页 → 域 → 加入域（Onboard a domain）**

将权威 DNS 迁至 Cloudflare，保留网站和邮件解析。

- 即使只有 `www` 对外服务，也要填可注册域名 `example.com`。选择快速扫描、手动输入或区域文件，再选择套餐。

- 对照旧区域核对 **DNS → 记录**。扫描可能遗漏 MX、TXT、子域委派 NS、通配符和服务记录。邮件主机保持“仅 DNS”。

- 常规完整设置需先在注册商处删除旧 DS，等 TTL 到期再切换。残留信任链会导致 `SERVFAIL`。

![切换前 → 复制记录 → 旧 DS 到期 / 注册商 → 替换 NS → 生效后启用 DNSSEC](./assets/diagram.svg)

- 从“概述”复制分配的两台名称服务器，在注册商处替换原有整组。只在子区域添加 NS 不会改变父区委派。

- 如有“立即检查名称服务器”可主动复查。注册商更新可能需 24 小时。传播期间保持新旧区域应答一致。状态为“活动”且旧 NS 缓存到期后，用新 DS 启用 DNSSEC。
