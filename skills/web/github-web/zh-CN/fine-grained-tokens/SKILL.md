---
name: github-web-fine-grained-tokens
title: "细粒度个人访问令牌与经典范围"
description: "将令牌限定到一个资源所有者、指定存储库和具体权限。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Fine-grained tokens", "Tokens (classic)", "Expiration", "Repository access"]
sources:
  - title: "GitHub Docs · 管理个人访问令牌"
    url: "https://docs.github.com/zh/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens"
  - title: "GitHub Docs · 令牌过期和吊销"
    url: "https://docs.github.com/zh/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation"
---

# 细粒度个人访问令牌与经典范围

1. 打开头像 → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**。

2. 填写 **Token name** 与 **Expiration**。组织策略可能限制有效期。在 **Resource owner** 选用户或组织。

3. 在 **Repository access** 选 **Only select repositories** 并指定库。**All repositories** 还覆盖该所有者未来创建的库。

![Resource owner → 单个帐户 · Repository access → 指定存储库 · Permissions → 允许的操作](./assets/fine-grained-tokens.svg)

4. 用 **Permissions** 仅授予所需操作，如 **Contents** 只读。令牌无法超出持有者自身的权限。

5. 点 **Generate token** 并在显示时保存令牌值。组织审批待处理时只能访问公共资源。

6. **Tokens (classic)** 使用 `repo` 等较宽范围，无法逐库选择。仅在细粒度令牌不支持且策略允许时采用。两类都可用 **Delete** 吊销。
