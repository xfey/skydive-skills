---
name: github-web-release-notes
title: "在两个标记间自动生成发行说明"
description: "选择比较范围，按标签归类已合并的更改。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Generate release notes", "Previous tag", "release.yml"]
sources:
  - title: "GitHub Docs · 自动生成的发行说明"
    url: "https://docs.github.com/zh/repositories/releasing-projects-on-github/automatically-generated-release-notes"
  - title: "GitHub Docs · 管理存储库中的发行版"
    url: "https://docs.github.com/zh/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
---

# 在两个标记间自动生成发行说明

1. 打开 **Releases → Draft a new release**，先设 **Choose a tag**，新标记还需选 **Target**。

2. 用 **Previous tag** 明确选择比较起点，同时维护多个版本系列时尤其重要。

3. 点说明框上方的 **Generate release notes**。GitHub 列出已合并的拉取请求、贡献者和完整更改日志链接。

![Previous tag → 范围起点 · 发行标记 → 范围终点 · 生成的说明 → 拉取请求与贡献者](./assets/release-notes.svg)

4. 打开比较链接核对标记范围。可编辑生成的 Markdown，补充中断性变更或迁移步骤。

5. 固定分组用 **Code → Add file → Create new file** 添加 `.github/release.yml`。在 `changelog.categories` 中将类别标题与拉取请求标签对应。

6. 用 `changelog.exclude` 排除指定标签或作者。将配置提交到默认分支，在草稿中生成说明查看分组。
