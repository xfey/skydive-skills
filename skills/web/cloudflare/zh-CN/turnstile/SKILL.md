---
name: cloudflare-turnstile
title: "Turnstile 小组件模式、主机名与密钥"
description: "将小组件限定到允许的域名，区分公开呈现和服务端校验。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Turnstile", "Sitekey", "Siteverify"]
sources:
  - title: "Cloudflare Docs · Create and manage widgets using the Cloudflare dashboard"
    url: "https://developers.cloudflare.com/turnstile/get-started/widget-management/dashboard/"
  - title: "Cloudflare Docs · Hostname management"
    url: "https://developers.cloudflare.com/turnstile/additional-configuration/hostname-management/"
  - title: "Cloudflare Docs · Validate the token"
    url: "https://developers.cloudflare.com/turnstile/get-started/server-side-validation/"
---

# Turnstile 小组件模式、主机名与密钥

**帐户 → Turnstile → 添加小组件**

将小组件限定到允许的域名，区分公开呈现和服务端校验。

- 填写小组件名称。若显示“区域”，按完成验证的访客所在地区选择。创建后无法更改该组件的区域。

- 在主机名管理填写纯主机名，省略通配符、协议、端口和路径。`example.com` 包含其子域。单个应用应选更具体的主机名。

- 托管模式自动决定何时交互。非交互式显示进度但无需点击。不可见模式隐藏组件。选“创建”。

![公开 Sitekey → 浏览器组件 → 一次性令牌 / 令牌与机密密钥 → Siteverify → 核对主机名](./assets/diagram.svg)

- 站点密钥 Sitekey 用于公开集成。机密密钥 Secret Key 仅存服务端。必须通过 Siteverify 并核对返回的主机名及预期动作。

- 令牌五分钟到期且仅能使用一次。过期或重复提交时获取新令牌。允许的域名可在组件设置中修改。
