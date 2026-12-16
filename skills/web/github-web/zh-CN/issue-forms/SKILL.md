---
name: github-web-issue-forms
title: "议题模板选择器与表单字段"
description: "在新建议题时提供可编辑的 Markdown 模板或结构化表单。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["议题讨论", "Issue forms", "ISSUE_TEMPLATE", "Set up templates"]
sources:
  - title: "GitHub Docs · 为存储库配置议题模板"
    url: "https://docs.github.com/zh/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository"
  - title: "GitHub Docs · 议题表单的语法"
    url: "https://docs.github.com/zh/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms"
---

# 议题模板选择器与表单字段

1. 打开存储库 **Settings → General → Features → Issues → Set up templates**。若无此入口先启用 Issues。

2. 选 **Add template → Preview and edit**，点铅笔，设置名称、说明、默认标题和标签。

3. 用 **Propose changes → Commit changes** 提交 Markdown 模板。贡献者可修改预填正文。

![.md → 预填 Markdown · .yml → 带验证的表单 · config.yml → 选择器设置](./assets/issue-forms.svg)

4. 结构化表单用 **Code → Add file → Create new file** 新建 `.github/ISSUE_TEMPLATE/bug.yml`，填写 `name`、`description` 和 `body` 列表。

5. 长文本用 `type: textarea`，选项用 `type: dropdown`。在 `attributes` 下设 `label`，必填项在 `validations` 下设 `required: true`。

6. 合入默认分支后打开 **Issues → New issue**。同目录 `config.yml` 的 `blank_issues_enabled` 控制是否允许空白议题。
