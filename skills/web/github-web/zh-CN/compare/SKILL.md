---
name: github-web-compare
title: "比较分支、提交与分支存储库"
description: "选择基于共同祖先或两个端点的差异，确认接收更改的分支。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Compare", "base", "head", "Across forks"]
sources:
  - title: "GitHub Docs · 比较提交"
    url: "https://docs.github.com/zh/pull-requests/how-tos/commit-changes/comparing-commits"
  - title: "GitHub Docs · 分支"
    url: "https://docs.github.com/zh/pull-requests/reference/branches"
---

# 比较分支、提交与分支存储库

1. 打开 **Pull requests → New pull request** 或在存储库网址后加 `/compare`。**base** 选目标，**compare** 选来源。

2. `/compare/main...topic` 从合并基点比较到 `topic` 顶端。拉取请求采用这种三点比较。

3. `/compare/main..topic` 直接比较两个当前文件树，仅在 `main` 上发生的改动可能显示为反向差异。

![三点比较从 A 到 C，二点比较从 B 到 C](./assets/compare.svg)

4. 用标记或提交 SHA 替换分支名即可比较指定版本。如需回溯五次提交，可用 `/compare/SHA~5...SHA`，两处 SHA 替换为同一提交。

5. 点 **compare across forks**，在同一分支网络中依次选 **base repository**、**base**、**head repository** 和 **compare**。

6. 跨所有者时可用 `/compare/main...OWNER:topic`。发起拉取请求前先看提交列表与文件差异。
