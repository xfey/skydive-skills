---
name: github-web-transfer-archive
title: "转让所有权或存档存储库"
description: "判断转让后的网址重定向范围，以及存档后哪些操作被冻结。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Danger Zone", "Transfer", "Archive", "Unarchive"]
sources:
  - title: "GitHub Docs · 转让仓库"
    url: "https://docs.github.com/zh/repositories/creating-and-managing-repositories/transferring-a-repository"
  - title: "GitHub Docs · 存档仓库"
    url: "https://docs.github.com/zh/repositories/archiving-a-github-repository/archiving-repositories"
---

# 转让所有权或存档存储库

1. 以管理员身份打开 **Settings → General → Danger Zone**。点 **Transfer** 连同议题、拉取请求和历史一起转让。

2. 选择自己的组织或 **Specify an organization or username**。目标须允许创建存储库且不得已有同名库。

3. 输入提示要求的库名，点 **I understand, transfer this repository**。个人接收方可能需要通过邮件接受。

![Transfer → 变更所有者 · Archive → 存储库只读 · Unarchive → 恢复编辑](./assets/transfer-archive.svg)

4. 原库链接会重定向，复用旧路径会破坏重定向。GitHub Pages 网址不会随存储库一起重定向。

5. 要保留所有权并冻结活动，选 **Archive this repository**，按提示输入库名并确认。代码、议题、拉取请求与权限变为只读。

6. 原有读者仍能访问存档。用 **Danger Zone → Unarchive this repository** 并确认可恢复修改。
