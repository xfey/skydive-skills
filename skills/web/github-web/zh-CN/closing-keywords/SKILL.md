---
name: github-web-closing-keywords
title: "关闭关键字与手动关联拉取请求"
description: "将议题关联到默认分支的合并操作，并按关联来源解除链接。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["议题讨论", "Development", "Fixes", "Closes", "Resolves"]
sources:
  - title: "GitHub Docs · 将拉取请求链接到议题"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue"
  - title: "GitHub Docs · 筛选和搜索议题以及拉取请求"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests"
---

# 关闭关键字与手动关联拉取请求

1. 在拉取请求说明中写 `Fixes #123`，也可用 **Closes** 或 **Resolves**。写在评论中或只写 `#123` 都不会关闭议题。

2. 跨库写 `Fixes OWNER/REPO#123`。多项要逐个加关键字，如 `Closes #12, fixes #34`。

3. 只有拉取请求面向默认分支时才解析说明里的关键字。启用自动关闭后，合并会关闭关联议题。

![Fixes #123 → 拉取请求说明 · 默认分支 → 合并目标 · 已关闭 → 合并后生效](./assets/closing-keywords.svg)

4. 提交消息中的关键字可在提交进入默认分支时关闭议题，但包含该提交的拉取请求未必列为关联项。

5. 有写入权限时点议题 **Development** 旁的齿轮，选择存储库与拉取请求，再点 **Apply**。每个议题最多关联十个拉取请求。

6. 手动关联可在 **Development** 取消。关键字生成的关联需编辑拉取请求说明，删除关闭短语。
