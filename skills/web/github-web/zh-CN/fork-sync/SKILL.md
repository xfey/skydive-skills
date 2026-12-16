---
name: github-web-fork-sync
title: "同步分支存储库并向上游提议更改"
description: "区分从上游接收提交与向上游发起拉取请求。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Sync fork", "Update branch", "Upstream", "Allow edits"]
sources:
  - title: "GitHub Docs · 同步分支"
    url: "https://docs.github.com/zh/pull-requests/how-tos/work-with-forks/syncing-a-fork"
  - title: "GitHub Docs · 从复刻创建拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork"
---

# 同步分支存储库并向上游提议更改

1. 在分支存储库的 **Code** 选择要更新的分支。展开文件列表上方的 **Sync fork**，查看上游传入的提交。

2. 点 **Update branch** 将上游更改带入分支存储库。若冲突阻止同步，GitHub 会提供通过拉取请求处理的选项。

3. 要反向贡献，在上游存储库点 **Pull requests → New pull request → compare across forks**。

![同步时上游更改进入分支存储库，向上游提交拉取请求时方向相反](./assets/fork-sync.svg)

4. **base repository** 和 **base** 选上游和目标分支，**head repository** 和 **compare** 选自己的分支存储库与工作分支。

5. 个人分支存储库的 **Allow edits from maintainers** 允许上游写入者修改拉取请求分支。如涉及工作流，留意额外权限提示。

6. 查看比较结果后点 **Create pull request**。后续对同一头部分支的修改会更新该拉取请求。
