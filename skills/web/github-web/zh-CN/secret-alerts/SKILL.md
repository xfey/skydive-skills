---
name: github-web-secret-alerts
title: "机密扫描警报与凭据吊销"
description: "定位泄露凭据，区分吊销凭据与关闭警报。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Secret scanning", "Report leak", "Revoke", "Close as"]
sources:
  - title: "GitHub Docs · 查看和筛选来自机密扫描的警报"
    url: "https://docs.github.com/zh/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/viewing-alerts"
  - title: "GitHub Docs · 解决机密扫描产生的警报"
    url: "https://docs.github.com/zh/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts"
  - title: "GitHub Docs · 修正泄露的机密"
    url: "https://docs.github.com/zh/code-security/tutorials/remediate-leaked-secrets"
---

# 机密扫描警报与凭据吊销

1. 在存储库打开 **Security and quality → Secret scanning**，选警报查看机密类型、可用的有效性状态与检出位置。

2. 通过文件或提交链接定位使用处。删除最新版本中的内容仍会保留历史记录，也不会让凭据失效。

3. 在签发方吊销泄露的凭据，并为依赖服务替换凭据。GitHub 令牌从个人 **Settings → Developer settings → Personal access tokens** 管理。

![警报 → 确认签发方 · 吊销或轮换 → 使旧值失效 · Close alert → 记录处理结果](./assets/secret-alerts.svg)

4. 私有库中符合条件的 GitHub 令牌可用 **Report leak** 报告给 GitHub 以便吊销。确认前查看受影响的集成。

5. 回到警报选择 **Close as**。确认失效后才选 **Revoked**，非机密匹配则选对应的误报原因。

6. 填写处理结果，避免复制机密，再点 **Close alert**。关闭仅记录分类处理结果，签发方的操作需另行完成。
