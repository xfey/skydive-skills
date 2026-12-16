---
name: github-web-auto-merge
title: "等待审查或检查时启用自动合并"
description: "设置满足分支要求后自动合并，识别自动取消的情形。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Auto-merge", "Required checks", "Disable auto-merge"]
sources:
  - title: "GitHub Docs · 自动合并拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request"
  - title: "GitHub Docs · 管理仓库中拉取请求的自动合并"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository"
---

# 等待审查或检查时启用自动合并

1. 管理员启用 **Settings → General → Pull Requests → Allow auto-merge** 后，具有写入权限的人可为单个拉取请求开启。

2. 在 **Conversation** 打开合并区。当必需检查仍在运行等原因导致暂时无法合并时，才会显示此选项。

3. 下拉选择允许的合并方式，点 **Enable auto-merge**，若提供提交消息框则可修改。

![Enable auto-merge → 选择方式 · 等待中 → 审查与检查 · 自动合并 → 满足要求](./assets/auto-merge.svg)

4. 点 **Confirm auto-merge**。必需审查与状态检查仍然生效，检查失败会继续等待。

5. 没有写入权限的人推送更改或切换基础分支时，GitHub 会关闭自动合并。分支存储库更新后重新查看合并区。

6. 作者或有写入权限的人可点 **Disable auto-merge** 取消等待，同时保留拉取请求。
