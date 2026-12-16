---
name: cloudflare-ddos
title: "受到攻击模式与 HTTP DDoS 覆盖"
description: "区分临时浏览器检查与自动 DDoS 缓解。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["DDoS", "受到攻击模式", "安全级别"]
sources:
  - title: "Cloudflare Docs · Under Attack mode"
    url: "https://developers.cloudflare.com/fundamentals/reference/under-attack-mode/"
  - title: "Cloudflare Docs · Security Level"
    url: "https://developers.cloudflare.com/waf/tools/security-level/"
  - title: "Cloudflare Docs · Configure in the dashboard"
    url: "https://developers.cloudflare.com/ddos-protection/managed-rulesets/http/http-overrides/configure-dashboard/"
---

# 受到攻击模式与 HTTP DDoS 覆盖

**域 → 概述 → 快速操作 → 受到攻击模式**

区分临时浏览器检查与自动 DDoS 缓解。

- Cloudflare 持续自动防护 DDoS。旧版“安全级别”显示始终受保护。基于威胁评分的高、中、低旧设置已过时。

- 发生需要额外检查的七层攻击时启用“受到攻击模式”。访客可能先看到中间质询页。

- 只需保护指定网页路径时使用“规则 → 概述 → 配置规则 → 我受到攻击”。排除无法呈现质询的 API 与 Webhook。

![HTTP DDoS → 托管检测 → 自动缓解 / 受到攻击模式 → 浏览器检查 → 访问网站](./assets/diagram.svg)

- 托管缓解到“安全性 → 安全规则 → DDoS 防护 → HTTP DDoS 攻击防护 → 创建覆盖”。灵敏度、操作与范围取决于套餐。

- 在“安全性 → 分析 → 事件”按服务查看操作。异常流量消退后关闭临时质询，自动防护仍继续。
