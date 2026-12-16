---
name: cloudflare-page-shield
title: "Page Shield 脚本清单与 CSP 规则"
description: "监控浏览器加载的资源，分阶段实施内容安全策略。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Page Shield", "客户端安全性", "CSP"]
sources:
  - title: "Cloudflare Docs · Get started with client-side security"
    url: "https://developers.cloudflare.com/client-side-security/get-started/"
  - title: "Cloudflare Docs · Create a content security rule in the dashboard"
    url: "https://developers.cloudflare.com/client-side-security/rules/create-dashboard/"
---

# Page Shield 脚本清单与 CSP 规则

**域 → 安全性 → 设置 → 客户端滥用**

监控浏览器加载的资源，分阶段实施内容安全策略。

- 在客户端安全性（原 Page Shield）启用持续脚本监控。检测依赖浏览器访问页面后提交的报告。

- 打开“安全性 → Web 资产 → 客户端资源”。检查脚本和连接的主机、资源 URL 及最近出现时间，对照受影响页面的预期依赖。

- 在“通知 → 添加”选择客户端安全性和可用警报类型。限定域并设置接收者。

![访问页面 → 浏览器报告 → 脚本清单 → 仅报告 CSP → 复核违规 → 强制策略](./assets/diagram.svg)

- 可用时进入“安全规则 → 创建 → 内容安全规则”。按主机或路径限定范围并设置脚本或连接来源。先用 Log 记录违规，再用 Allow 强制执行来源列表。

- 强制执行前检查 CSP 违规中的动态依赖。多条强制 CSP 会同时生效，新增宽松策略无法放宽源站限制。
