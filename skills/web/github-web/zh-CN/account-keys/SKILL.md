---
name: github-web-account-keys
title: "帐户 SSH 与 GPG 公钥"
description: "区分身份验证与签名密钥，核对帐户登记的公钥。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "SSH and GPG keys", "Authentication key", "Signing key"]
sources:
  - title: "GitHub Docs · 将新的 SSH 密钥添加到GitHub帐户"
    url: "https://docs.github.com/zh/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account"
  - title: "GitHub Docs · 将 GPG 密钥添加到GitHub帐户"
    url: "https://docs.github.com/zh/authentication/managing-commit-signature-verification/adding-a-gpg-key-to-your-github-account"
  - title: "GitHub Docs · 检查 SSH 密钥"
    url: "https://docs.github.com/zh/authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys"
---

# 帐户 SSH 与 GPG 公钥

1. 打开个人 **Settings → SSH and GPG keys**。**New SSH key** 将公钥登记到帐户，可用于有权限的存储库。

2. 填写易识别的 **Title**。访问验证选 **Authentication Key**，验证提交与标记签名选 **Signing Key**。

3. 在 **Key** 粘贴完整 SSH 公钥并点 **Add SSH key**。同一公钥兼作两种用途时须分别登记两次。

![SSH · 身份验证 → 帐户访问 · SSH · 签名 → 签名验证 · GPG · 公钥 → 签名验证](./assets/account-keys.svg)

4. OpenPGP 选 **New GPG key**。粘贴含 BEGIN 与 END 行的完整公钥块，点 **Add GPG key**。

5. GPG 验证要求提交者电子邮件与密钥身份及帐户已验证邮箱匹配。添加公钥不会给已有提交补签。

6. 在设置页核对指纹与最近使用情况，用 **Delete** 删除废弃登记。存储库部署密钥另有设置页。
