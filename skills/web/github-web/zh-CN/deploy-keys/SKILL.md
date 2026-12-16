---
name: github-web-deploy-keys
title: "存储库部署密钥与写入权限"
description: "独立于个人帐户管理单个存储库的 SSH 部署凭据。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Deploy keys", "Allow write access", "SSH"]
sources:
  - title: "GitHub Docs · 管理部署密钥"
    url: "https://docs.github.com/zh/authentication/connecting-to-github-with-ssh/managing-deploy-keys"
  - title: "GitHub Docs · 审查您的部署密钥"
    url: "https://docs.github.com/zh/authentication/keeping-your-account-and-data-secure/reviewing-your-deploy-keys"
---

# 存储库部署密钥与写入权限

1. 以存储库管理员身份打开 **Settings → Deploy keys → Add deploy key**。组织策略可能限制此选项。

2. 在 **Title** 标明部署主机，**Key** 仅粘贴 SSH 公钥。私钥保留在部署系统中。

3. 只读部署不勾选 **Allow write access**。启用后部署身份可推送更改。

![公钥 → 存储库设置 · 私钥 → 部署主机 · 写入权限 → 可选授权](./assets/deploy-keys.svg)

4. 点 **Add key**。部署密钥绑定单个存储库，独立于添加它的用户。

5. 每个存储库使用独立的密钥对。移除添加者的协作者权限不会吊销密钥，部署密钥也不会自动过期。

6. 在 **Deploy keys** 核对列表。对不再使用的条目点 **Delete** 吊销。更改写入权限需替换条目。
