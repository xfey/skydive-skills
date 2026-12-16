---
name: cloudflare-address-records
title: "A、AAAA、CNAME 目标与 TTL"
description: "选择地址或别名解析，按递归解析器缓存时间安排变更。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["A", "AAAA", "CNAME", "TTL"]
sources:
  - title: "Cloudflare Docs · DNS record types"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/"
  - title: "Cloudflare Docs · Time to Live (TTL)"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/"
---

# A、AAAA、CNAME 目标与 TTL

**域 → DNS → 记录 → 添加记录**

选择地址或别名解析，按递归解析器缓存时间安排变更。

- 先选“类型”。“名称”用 `@` 表示区域根域，用 `www` 表示相对名称。保存前核对展开后的全名。

- **A** 填 IPv4，如 `192.0.2.10`。**AAAA** 填 IPv6，如 `2001:db8::10`。双栈迁移时要同步更新两种地址。

- **CNAME** 的目标填主机名，如 `origin.example.net`，去掉协议、路径及端口。先处理同名冲突的 A、AAAA 或 CNAME。

![A → 192.0.2.10 · AAAA → 2001:db8::10 · CNAME → origin.example.net](./assets/diagram.svg)

- 已代理记录的 **TTL** 固定为“自动”（300 秒）。仅 DNS 可选自动或 60 秒至一天，企业版最低 30 秒。

- 仅 DNS 记录至少提前一个旧 TTL 降低生存时间。已有应答仍按旧值过期，清除 HTTP 缓存对此无效。
