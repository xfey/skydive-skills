---
name: cloudflare-bulk-redirects
title: "批量重定向列表与子路径匹配"
description: "激活帐户级 URL 映射并控制后缀传递。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["批量重定向", "CSV", "子路径"]
sources:
  - title: "Cloudflare Docs · Create Bulk Redirects in the dashboard"
    url: "https://developers.cloudflare.com/rules/url-forwarding/bulk-redirects/create-dashboard/"
  - title: "Cloudflare Docs · URL redirect parameters"
    url: "https://developers.cloudflare.com/rules/url-forwarding/bulk-redirects/reference/parameters/"
---

# 批量重定向列表与子路径匹配

**域 → 规则 → 设置 → 批量重定向**

激活帐户级 URL 映射并控制后缀传递。

- 在批量重定向列表中选择“创建批量重定向列表”。命名后手动录入或上传 CSV，为已代理来源主机配置静态映射。

- 最简一行如 `https://example.com/old,https://example.com/new,301`。在预览中检查来源、目标和状态码，避免重复来源。

- “子路径匹配”覆盖下级路径。同时保留路径后缀时，`/old/` 映射至 `/new/` 会把 `/old/a` 送到 `/new/a`。关闭保留后缀则都落到目标本身。

![/old/a → 保留后缀 → /new/a / /old/a → 丢弃后缀 → /new/](./assets/diagram.svg)

- “包括子域”独立扩展主机范围。“保留查询字符串”传递请求参数。逐行核对这两个选项。

- 点“继续前往重定向规则”，选择该列表并保存部署。仅建列表不会生效。更早的单个重定向可能已结束请求。
