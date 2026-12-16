---
name: github-web-push-protection
title: "网页提交时的推送保护"
description: "移除被阻止的值，或按存储库规则为确认的误报申请例外。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Push protection", "Allow secret", "Start request"]
sources:
  - title: "GitHub Docs · 通过 GitHub UI 使用推送保护功能"
    url: "https://docs.github.com/zh/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-github-ui"
  - title: "GitHub Docs · 为存储库启用推送保护"
    url: "https://docs.github.com/zh/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection"
---

# 网页提交时的推送保护

1. 网页编辑器点 **Commit changes** 触发推送保护时，查看弹窗中的机密类型和位置。此时提交已被阻止。

2. 若为真实凭据，返回编辑器，从待提交的更改中删除全部出现位置。已泄露的凭据还需在签发方轮换。

3. Actions 的敏感配置可存到 **Settings → Secrets and variables → Actions → New repository secret**。清理后重新提交。

![真实机密 → 移除并轮换 · 误报 → 说明原因 · 委派绕过 → 等待审查者决定](./assets/push-protection.svg)

4. 独立确认匹配值无风险后，获准人员可按实际情况选择 **It's a false positive** 或 **It's used in tests**，再点 **Allow secret**。

5. 启用委派绕过时点 **Start request**，说明匹配原因但不要引用敏感值，点 **Submit request** 交由审查者决定。

6. 绕过操作可能生成机密扫描警报并通知管理员，不会改变凭据的有效性。
