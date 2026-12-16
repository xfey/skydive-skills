---
name: cloudflare-access-passkeys
title: "Access 登录通行密钥"
description: "为 Access 应用启用通行密钥登录并注册设备验证器。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["通行密钥", "WebAuthn", "Access"]
sources:
  - title: "Cloudflare Docs · Passkeys"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/passkeys/"
  - title: "Cloudflare Docs · Two-factor authentication"
    url: "https://developers.cloudflare.com/fundamentals/user-profiles/2fa/"
---

# Access 登录通行密钥

**Zero Trust → 集成 → 身份提供商 → 添加身份提供商 → 通行密钥**

为 Access 应用启用通行密钥登录并注册设备验证器。

- 添加通行密钥并保存。启用登录页自动提示后，回访用户会看到浏览器的通行密钥选择框。

- 打开“访问控制 → 应用程序 → ⋯ → 编辑 → 登录方式”。若未接受所有可用身份提供商，在允许列表加入通行密钥。

- 打开受保护应用，选择“使用通行密钥登录 → 还没有通行密钥？立即设置”。使用可用登录方式验证身份。

![启用提供商 → 应用登录方式 → 核验身份 → 添加通行密钥 → 设备确认 → 检查策略](./assets/diagram.svg)

- 命名凭据并选择添加通行密钥，完成浏览器或系统提示。后续登录仍须符合应用策略。

- 在“团队和资源 → 用户”管理用户凭据。仪表板管理员的第二因素需在“我的个人资料 → 身份验证”另行设置。
