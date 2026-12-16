---
name: github-web-merge-methods
title: "合并提交、压缩与变基"
description: "根据合并方式预判基础分支的提交历史。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Merge commit", "Squash and merge", "Rebase and merge"]
sources:
  - title: "GitHub Docs · 关于GitHub上的合并方法"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github"
  - title: "GitHub Docs · 合并拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request"
---

# 合并提交、压缩与变基

1. 在 **Conversation** 底部展开合并按钮旁的箭头。可选方式由存储库 **Settings → General → Pull Requests** 控制。

2. **Create a merge commit → Merge pull request** 保留分支上的各次提交，并新增含两个父级的合并提交。

3. **Squash and merge** 在基础分支生成一个新提交。编辑标题与正文，概括整体变化。

![Merge → 保留 A、B 并新增 M · Squash → 合为新提交 S · Rebase → 重写为 A′、B′](./assets/merge-methods.svg)

4. **Rebase and merge** 逐个重放提交，生成新 SHA，不新增合并提交。冲突可能使此选项不可用。

5. 要求线性历史时可用压缩或变基。压缩后继续使用长期头部分支，旧提交可能再次出现在后续拉取请求中。

6. 核对目标后点对应确认按钮，如 **Confirm squash and merge**。若必须排队，则由队列配置决定最终合并方式。
