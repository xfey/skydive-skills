---
name: github-web-private-reports
title: "私人漏洞报告与分类处理"
description: "私下提交漏洞报告，并转入尚未公开的安全公告草稿。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Private vulnerability reporting", "Report a vulnerability", "Advisories"]
sources:
  - title: "GitHub Docs · 为存储库配置私人漏洞报告"
    url: "https://docs.github.com/zh/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository"
  - title: "GitHub Docs · 私下报告安全漏洞"
    url: "https://docs.github.com/zh/code-security/how-tos/report-and-fix-vulnerabilities/report-privately"
  - title: "GitHub Docs · 管理私下报告的安全漏洞"
    url: "https://docs.github.com/zh/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/manage-vulnerability-reports"
---

# 私人漏洞报告与分类处理

1. 公共库在 **Settings → Advanced Security → Private vulnerability reporting → Enable** 开启。仅发布 `SECURITY.md` 不会启用此表单。

2. 报告者打开 **Security and quality → Report a vulnerability**。若无入口，按存储库安全策略提供的私下联系途径报告。

3. 填写标题、受影响的软件包与版本、影响和说明。点 **Submit report** 私下发送给维护者。

![Submit report → 私人报告 · 维护者审查 → 确认影响 · 接受报告 → 公告草稿](./assets/private-reports.svg)

4. GitHub 将报告者列为拟议公告的协作者并发出署名邀请。公开议题会披露报告内容。

5. 维护者在 **Security and quality** 的 **Reporting** 下打开 **Advisories**，选报告，通过私密评论澄清情况。

6. 确认报告后点 **Accept and open as draft** 转入私下协作。正式公开还需单独发布。
