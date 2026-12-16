---
name: github-web-code-scanning
title: "代码扫描路径与警报解决方式"
description: "按分支解读扫描结果，区分修复验证与忽略警报。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则安全", "Code scanning", "CodeQL", "Show paths", "Dismiss alert"]
sources:
  - title: "GitHub Docs · 访问存储库的代码扫描警报"
    url: "https://docs.github.com/zh/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts"
  - title: "GitHub Docs · 解决代码扫描警报"
    url: "https://docs.github.com/zh/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts"
---

# 代码扫描路径与警报解决方式

1. 打开 **Security and quality → Code scanning**，按分支、工具或严重性筛选，点警报标题。

2. 阅读规则说明和高亮的源码位置。CodeQL 结果可展开 **Show more** 查看修复建议。

3. 数据流警报可点 **Show paths**，从源到接收点逐步查看报告的位置，并检查是否列出多条路径。

![扫描结果 → 规则与位置 · Show paths → 数据流 · 重新扫描 → 确认修复](./assets/code-scanning.svg)

4. 在 **Affected branches** 选分支，查看报告警报的分析配置。不同分支的结果可能不同。

5. 修正后等待相关配置重新分析更新后的分支。已修复状态取决于对受影响代码的新分析结果。

6. 不适用的结果可点 **Dismiss alert**，选择原因并记录背景。忽略对各分支生效，且可能需要批准。
