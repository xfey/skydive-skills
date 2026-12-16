---
name: github-web-codeowners
title: "代码所有者匹配与自动审查请求"
description: "按路径分派审查，并区分自动请求和强制批准。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "CODEOWNERS", "Reviewers", "Branch protection"]
sources:
  - title: "GitHub Docs · 关于代码所有者"
    url: "https://docs.github.com/zh/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners"
  - title: "GitHub Docs · 更改拉取请求的阶段"
    url: "https://docs.github.com/zh/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request"
---

# 代码所有者匹配与自动审查请求

1. 从 **Code → Add file → Create new file** 创建 `.github/CODEOWNERS`。GitHub 按 `.github/`、根目录、`docs/` 顺序采用首个匹配文件。

2. 先写 `* @ORG/core`，下方再写 `/docs/ @ORG/docs`。路径区分大小写，以最后匹配的行为准。

3. 共同所有者写在同一行。个人需有写入权限，团队须可见且被明确授予写入权限。

![* @ORG/core → 默认所有者 · /docs/ @ORG/docs → 后续匹配 · /docs/api.md → 仅文档团队](./assets/codeowners.svg)

4. 用 **Commit changes** 提交，并将文件合入目标基础分支。打开文件可查看高亮的无效行。

5. 可审查的拉取请求或转为 **Ready for review** 的草稿会请求匹配的所有者审查。向上游提议时以上游基础分支的文件为准。

6. 在目标分支规则中启用 **Require review from Code Owners** 才强制批准。同一模式有多个所有者时，其中一人批准即可满足该项。
