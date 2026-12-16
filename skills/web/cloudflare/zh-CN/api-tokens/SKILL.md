---
name: cloudflare-api-tokens
title: "用户与帐户 API 令牌权限范围"
description: "按权限、资源、来源 IP 和有效期限制令牌。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["API 令牌", "全局 API 密钥", "范围"]
sources:
  - title: "Cloudflare Docs · Create API token"
    url: "https://developers.cloudflare.com/fundamentals/api/get-started/create-token/"
  - title: "Cloudflare Docs · Account API tokens"
    url: "https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/"
---

# 用户与帐户 API 令牌权限范围

**我的个人资料 → API 令牌 → 创建令牌**

按权限、资源、来源 IP 和有效期限制令牌。

- 用户令牌受创建者权限限制。帐户持有的自动化凭据可到“管理帐户 → 帐户 API 令牌”或“设置 → 帐户设置 → 帐户 API 令牌”。使用托管 API 令牌前核对产品支持。

- 选择模板或从头开始。DNS 用区域策略，Workers 等帐户资源用帐户策略。全局 API 密钥携带广泛的用户权限，优先用限定令牌。

- 盘点 DNS 选“区域 → DNS → 读取”，仅包含特定域。需要修改时才选编辑。逐项检查模板中其他策略授予的权限。

![区域策略 → 读取 DNS → example.com → 出口 IP → 到期时间 → 限定令牌](./assets/diagram.svg)

- 客户端 IP 地址筛选中允许调用方稳定的出口 IP 或 CIDR。令牌有效期（TTL）可选预设或自定义日期。动态出口可能导致允许列表失配。

- 继续至摘要，核对范围并创建。令牌值只显示一次，请保存至安全位置。验证替代凭据后再撤销旧令牌。
