---
name: github-web-blame-history
title: "逐行追溯与文件历史"
description: "定位一行代码的最后修改，越过无关更改继续回溯。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Blame", "History", "Commits"]
sources:
  - title: "GitHub Docs · 查看并了解文件"
    url: "https://docs.github.com/zh/repositories/working-with-files/using-files/viewing-and-understanding-files"
  - title: "GitHub Docs · 提交"
    url: "https://docs.github.com/zh/pull-requests/reference/commits"
  - title: "GitHub Docs · 比较提交"
    url: "https://docs.github.com/zh/pull-requests/how-tos/commit-changes/comparing-commits"
---

# 逐行追溯与文件历史

1. 在 **Code** 选分支，点文件树上方的 **Commits** 查看分支历史。打开文件后点 **History** 只看该路径的提交。

2. 点提交消息或短 SHA 查看该次差异，用父提交链接查阅之前的快照。

3. 在文件中点 **Blame**。每个区块列出最后修改这些行的作者、日期和提交。

![Blame → 最近修改 · 上一个版本 → 更早的归属 · 提交详情 → 完整差异](./assets/blame-history.svg)

4. 若格式调整掩盖了原始修改，点该提交旁标有 **View blame prior to this change** 的重叠矩形图标。

5. 在旧快照中按内容重新定位并重复回溯。行号可能变化，最后修改者也可能并非原作者。

6. 若显示 **Ignoring revisions in .git-blame-ignore-revs**，可在逐行视图网址的 SHA 后加 `~` 显示被跳过的更改。点 **Code** 退出。
