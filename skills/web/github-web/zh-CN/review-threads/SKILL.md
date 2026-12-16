---
name: github-web-review-threads
title: "解决与重开审查对话"
description: "判断评论是原定位已过时，还是反馈已处理。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Conversations", "Outdated", "Resolve conversation"]
sources:
  - title: "GitHub Docs · 评论拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
  - title: "GitHub Docs · 关于受保护分支"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches"
---

# 解决与重开审查对话

1. 打开 **Files changed → Conversations**，跨文件查找未解决、已解决和过时的对话。

2. 点对话跳到差异位置，展开折叠的回复，再将建议与当前代码对比。

3. **Outdated** 表示后续更改影响了原差异上下文，提出的问题仍可能未解决。

![Unresolved → 仍待跟进 · Outdated → 原定位行已变化 · Resolved → 对话已结束](./assets/review-threads.svg)

4. 在原对话中回复可保留上下文。拉取请求作者或有写入权限的人可点 **Resolve conversation**。

5. 对话会折叠。若问题再次出现，展开后点 **Unresolve conversation** 重新打开。

6. **Require conversation resolution before merging** 单独检查未解决对话。解决对话不会改变审查结论。
