---
name: github-web-security-advisories
title: "起草并发布安全公告"
description: "记录受影响版本，协调署名，并在发布前申请 CVE。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Advisories", "CVE", "Publish advisory"]
sources:
  - title: "GitHub Docs · 创建存储库安全公告"
    url: "https://docs.github.com/zh/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/create-repository-advisory"
  - title: "GitHub Docs · 发布存储库安全公告"
    url: "https://docs.github.com/zh/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/publish-repository-advisory"
---

# 起草并发布安全公告

1. 在公共库选 **Security and quality → Advisories → New draft security advisory**，或打开已接受报告的公告草稿。

2. 填写生态系统、软件包及受影响版本范围。有补丁时写明首个修补版本，便于下游选择升级版本。

3. 在 **CVE identifier** 填已有编号或选择稍后申请。补充严重性、说明和修复信息。

![草稿 → 私下协调 · Request CVE → 按需申请编号 · Publish advisory → 公开披露](./assets/security-advisories.svg)

4. 在 **Credits** 添加贡献者与署名类型，点 **Create draft security advisory**。已接受的署名会随公告公开。

5. 若选 **Request CVE ID later**，发布按钮位置会显示 **Request CVE**，发布前需先完成申请。

6. 先完成临时私有分支存储库中的协作。**Publish advisory** 会公开公告并删除该临时分支存储库。
