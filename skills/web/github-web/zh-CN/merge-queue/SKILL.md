---
name: github-web-merge-queue
title: "合并队列顺序与组合检查"
description: "跟踪排队的拉取请求如何与最新基础分支及前序更改一起接受检查。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Merge queue", "Merge when ready", "merge_group"]
sources:
  - title: "GitHub Docs · 将拉取请求与合并队列合并"
    url: "https://docs.github.com/zh/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue"
  - title: "GitHub Docs · 管理合并队列"
    url: "https://docs.github.com/zh/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue"
---

# 合并队列顺序与组合检查

1. 基础分支启用 **Require merge queue** 时，在合并区点 **Merge when ready → Confirm merge when ready**。

2. 尚未满足入队要求时，拉取请求先等待自动合并。用 **Disable auto-merge** 可取消等待。

3. 点时间线底部的 **merge queue** 链接查看队列位置和检查进度。

![基础分支 + PR 1 → 第一组 · 基础分支 + PR 1 + PR 2 → 第二组 · 检查通过 → 按序合并](./assets/merge-queue.svg)

4. GitHub 把最新基础分支与队列前方更改组成临时组测试，仅原拉取请求检查通过还不足以合并。

5. 必需的 Actions 工作流须为 `merge_group` 报告检查结果。缺失结果可能超时，失败项可能出队，后续组随之重建。

6. 点 **Remove from queue** 撤出已排队的拉取请求。通过检查的组按队列配置的方式合并。
