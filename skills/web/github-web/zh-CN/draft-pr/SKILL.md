---
name: github-web-draft-pr
title: "拉取请求草稿与审查时机"
description: "控制何时请求审查，以及何时允许合并。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Draft", "Ready for review", "Reviewers"]
sources:
  - title: "GitHub Docs · 创建拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/create-pull-requests/creating-a-pull-request"
  - title: "GitHub Docs · 更改拉取请求的阶段"
    url: "https://docs.github.com/zh/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request"
---

# 拉取请求草稿与审查时机

1. 点 **Pull requests → New pull request**。**base** 选接收更改的分支，**compare** 选含更改的分支。

2. 查看差异，点 **Create pull request**，填写标题和说明。

3. 展开最终 **Create pull request** 按钮旁的箭头，选 **Create draft pull request**。是否可用取决于计划和可见性。

![Draft → 正在修改 · Ready for review → 请求所有者审查 · Convert to draft → 暂停合并](./assets/draft-pr.svg)

4. 草稿仍可查看和评论，但无法合并，也不会自动请求代码所有者审查。

5. 点合并区的 **Ready for review** 请求匹配的代码所有者审查。用 **Reviewers** 另选个人或团队。

6. 作者或具有写入权限的人可选 **Reviewers → Convert to draft** 并确认。已有讨论会保留。
