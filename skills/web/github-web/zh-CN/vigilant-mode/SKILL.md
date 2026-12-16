---
name: github-web-vigilant-mode
title: "警戒模式与签名验证徽章"
description: "作者与提交者不同时，判断签名验证状态的含义。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["帐户权限", "Vigilant mode", "Verified", "Partially verified", "Unverified"]
sources:
  - title: "GitHub Docs · 关于提交签名验证"
    url: "https://docs.github.com/zh/authentication/managing-commit-signature-verification/about-commit-signature-verification"
  - title: "GitHub Docs · 显示所有提交的验证状态"
    url: "https://docs.github.com/zh/authentication/managing-commit-signature-verification/displaying-verification-statuses-for-all-of-your-commits"
  - title: "GitHub Docs · 检查您的提交和标签签名验证状态"
    url: "https://docs.github.com/zh/authentication/troubleshooting-commit-signature-verification/checking-your-commit-and-tag-signature-verification-status"
---

# 警戒模式与签名验证徽章

1. 打开拉取请求的 **Commits** 或存储库 **Releases → Tags**，点提交或标记旁的验证徽章查看签名。

2. **Verified** 表示 GitHub 已验证签名。GitHub 会自动签署网页界面创建的提交。徽章不代表已获审查批准或检查通过。

3. 未启用警戒模式时，未签名提交通常没有徽章。签名无效或无法验证时可显示 **Unverified**。

![Verified → 签名有效 · Partially verified → 另有启用警戒模式的作者 · Unverified → 验证失败或缺少签名](./assets/vigilant-mode.svg)

4. 在个人 **Settings → SSH and GPG keys → Vigilant mode** 勾选 **Flag unsigned commits as unverified**。

5. 此后，以你为作者或提交者的未签名提交可显示 **Unverified**。该设置只调整显示，不实施分支规则。

6. **Partially verified** 表示提交者签名有效，但另有作者启用了警戒模式。该签名无法证明另一作者同意此次提交。
