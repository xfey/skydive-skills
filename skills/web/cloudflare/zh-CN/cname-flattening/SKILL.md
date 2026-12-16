---
name: cloudflare-cname-flattening
title: "根域 CNAME 扁平化与验证"
description: "判断别名何时返回 IP 地址，何时能查到 CNAME 本身。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["CNAME", "根域", "扁平化"]
sources:
  - title: "Cloudflare Docs · Setup"
    url: "https://developers.cloudflare.com/dns/cname-flattening/set-up-cname-flattening/"
  - title: "Cloudflare Docs · Proxy status"
    url: "https://developers.cloudflare.com/dns/proxy-status/"
---

# 根域 CNAME 扁平化与验证

**域 → DNS → 设置 → CNAME 扁平化**

判断别名何时返回 IP 地址，何时能查到 CNAME 本身。

- 在“记录”添加指向服务商目标的 CNAME，名称填 `@`。Cloudflare 沿别名链解析并返回地址，让根域的 NS 与 SOA 得以共存。

- 所有套餐都自动扁平化根域。已代理别名也会返回边缘地址。根域即使切换为仅 DNS，仍会扁平化。

- 付费套餐可比较区域级“扁平化所有 CNAME”和“记录 → 编辑”里的单条扁平化选项。全局扁平化可能隐藏验证别名。

![@ · CNAME → 解析别名链 → A / AAAA / _verify → 仅 DNS · 外部目标 → 可见 CNAME](./assets/diagram.svg)

- 若服务商明确查询 CNAME，使用仅 DNS 的子域并关闭可选扁平化。同一区域内的目标仍会自动扁平化。

- 若无可用地址，检查最终目标的 A/AAAA 及循环引用。仅保存别名无法补足缺失的地址。
