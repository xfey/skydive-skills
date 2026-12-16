---
name: cloudflare-configuration-rules
title: "按路径覆盖区域配置"
description: "仅对命中的请求调整 SSL、安全性及脚本设置。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["配置规则", "Rocket Loader", "SSL"]
sources:
  - title: "Cloudflare Docs · Configuration Rules settings"
    url: "https://developers.cloudflare.com/rules/configuration-rules/settings/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# 按路径覆盖区域配置

**域 → 规则 → 概述 → 创建规则 → 配置规则**

仅对命中的请求调整 SSL、安全性及脚本设置。

- 选择自定义筛选表达式，限定路径边界，如 `http.request.uri.path eq "/admin" or starts_with(http.request.uri.path, "/admin/")`。这样会排除 `/administrator`。

- 在执行操作中添加 Rocket Loader 并关闭，避免匹配页面的脚本执行顺序变化。无关设置留空，沿用域默认值。

- SSL 选择后端支持的回源模式，优先完全（严格）。此阶段无法修复访客 TLS 握手失败。

![/admin/edit → 命中目录 → 关闭 Rocket Loader / /administrator → 范围外 → 沿用域默认值](./assets/diagram.svg)

- 可用“我受到攻击”临时检查指定页面的浏览器。“浏览器完整性检查”单独控制。机器接口应避免浏览器质询。

- 按 URL 重写后的路径判断。两条命中规则修改同一选项时，将更具体的覆盖放在后面，再部署。
