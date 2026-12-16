---
name: github-web-dependabot
title: "Dependabot 警报与安全更新拉取请求"
description: "查找有漏洞的依赖项，核对修补版本并跟踪更新合并。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Dependabot alerts", "Security updates", "Vulnerabilities"]
sources:
  - title: "GitHub Docs · 配置 Dependabot 警报"
    url: "https://docs.github.com/zh/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts"
  - title: "GitHub Docs · 配置 Dependabot 安全更新"
    url: "https://docs.github.com/zh/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates"
  - title: "GitHub Docs · 查看和更新 Dependabot 警报"
    url: "https://docs.github.com/zh/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts"
---

# Dependabot 警报与安全更新拉取请求

1. 在 **Settings → Advanced Security** 按需启用依赖关系图与 **Dependabot alerts**。自动修复拉取请求需另开 **Dependabot security updates**。

2. 打开 **Security and quality → Dependabot → Vulnerabilities**。旧版 **Security** 布局中对应 **Dependabot alerts**。

3. 按严重性或生态系统筛选。打开警报核对清单文件、受影响范围、依赖范围和首个修补版本。

![警报 → 受影响版本 · 更新拉取请求 → 已修补依赖项 · 合并 → 重新检查依赖关系图](./assets/dependabot.svg)

4. 打开关联拉取请求，或在可用时点 **Create Dependabot security update**。有时尚无兼容的修补版本。

5. 检查清单、锁定文件差异与必需检查。合并后等依赖关系图更新，在 **Closed** 查看已修复警报。

6. **Dismiss → 原因 → Dismiss alert** 只记录处置决定，不改变版本。已忽略警报可重新打开，已修复警报不能。
