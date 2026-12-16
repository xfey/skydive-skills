---
name: cloudflare-r2-s3-tokens
title: "R2 S3 凭据与存储桶范围"
description: "签发限定存储桶的 S3 密钥并选择正确端点。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["R2", "S3", "Access Key ID"]
sources:
  - title: "Cloudflare Docs · Authentication"
    url: "https://developers.cloudflare.com/r2/api/tokens/"
---

# R2 S3 凭据与存储桶范围

**R2 对象存储 → 概述 → 帐户详细信息 → API 令牌 → 管理**

签发限定存储桶的 S3 密钥并选择正确端点。

- 选择创建帐户 API 令牌以归帐户持有，或创建用户 API 令牌以关联当前成员。为每个集成单独命名。

- 下载选对象读取，上传及变更选对象读写。管理员权限还涉及桶管理。

- 选择指定存储桶，并在支持时设置有效期。生成后立即保存访问密钥 ID 和机密访问密钥，后者只显示一次。

![访问密钥 ID → 机密访问密钥 → 签名请求 / S3 端点 → 桶范围 → 对象访问](./assets/diagram.svg)

- S3 客户端使用 `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`，支持时区域填 `auto`。受司法辖区限制的桶须用 R2 显示的专用端点。

- 将 S3 密钥对填入客户端凭据栏。公开分发 URL 和 Cloudflare Bearer 令牌用于其他接口。轮换时先验证新密钥对再撤销旧凭据。
