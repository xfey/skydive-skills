---
name: github-web-merge-conflicts
title: "用网页编辑器解决行冲突"
description: "处理同一行的冲突，判断解决结果写入哪个分支。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Web editor", "Resolve conflicts", "Commit merge"]
sources:
  - title: "GitHub Docs · 解决GitHub上的合并冲突"
    url: "https://docs.github.com/zh/pull-requests/how-tos/merge-and-close-pull-requests/resolving-a-merge-conflict-on-github"
---

# 用网页编辑器解决行冲突

1. 在拉取请求 **Conversation** 底部的合并区点 **Resolve conflicts**。网页编辑器仅支持简单的行更改冲突。

2. 若按钮禁用，网页编辑器无法处理此冲突。可以编辑时，在 **Conflicting files** 中选文件。

3. 在 `<<<<<<<` 与 `>>>>>>>` 之间整理两侧内容，写成最终文本，删除包括 `=======` 在内的所有标记行。

![基础与头部分支 → 行内容冲突 · Mark as resolved → 逐文件标记 · Commit merge → 更新头部分支](./assets/merge-conflicts.svg)

4. 逐块处理后点 **Mark as resolved**。对左侧其余文件重复此操作。

5. 点 **Commit merge**，整个基础分支会合入头部分支。头部分支受保护时可能需要另建分支。

6. 按提示确认写入目标。重新查看 **Files changed** 和检查结果，随后还需单独将拉取请求合入基础分支。
