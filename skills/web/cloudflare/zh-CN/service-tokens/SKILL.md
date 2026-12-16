---
name: cloudflare-service-tokens
title: "Access 服务令牌与凭据轮换"
description: "使用具名凭据对和服务身份验证策略授权非浏览器客户端。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Access", "Service Auth", "服务令牌"]
sources:
  - title: "Cloudflare Docs · Service tokens"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/"
  - title: "Cloudflare Docs · Policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/"
---

# Access 服务令牌与凭据轮换

**Zero Trust → 访问控制 → 服务凭据 → 服务令牌**

使用具名凭据对和服务身份验证策略授权非浏览器客户端。

- 选择创建服务令牌。为每个客户端单独命名，设置服务令牌有效期并生成令牌。

- 复制客户端 ID 和仅显示一次的客户端机密。机密存入调用方的机密管理器。仅创建令牌不会授予应用访问权。

- 编辑 Access 应用。关联服务身份验证策略，选择“包含 → 服务令牌”，按名称选择此令牌并保存应用。

![ID 与机密 → 服务身份验证 → 已授权令牌 / 仅 ID → 缺少机密 → 未获授权](./assets/diagram.svg)

- 在客户端配置 HTTPS 标头 `CF-Access-Client-Id` 和 `CF-Access-Client-Secret`。仅使用服务身份验证的应用每次请求都要携带两者。

- 轮换时先授权第二枚令牌，更新调用方并确认访问成功，再撤销旧令牌。仅延长有效期会保留现有机密。
